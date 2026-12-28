#!/usr/bin/env python3
"""Consistency checks across every Ochre port.

  1. Each syntax role gets the same palette role in Emacs and VS Code.
  1c. The same kind of code gets the same color in every language.
  2. Emacs, VS Code, Ghostty and iTerm2 use the same 16 terminal colors.
  3. Contrast stays within the design targets.
     This includes text on selections, search matches and diffs, and the
     3:1 that WCAG asks of focus outlines and input borders.
  1b. Interface colors (selection, search, brackets, change marks, tabs)
     match between Emacs, VS Code, Ghostty and Chrome.
  4. The Chrome theme uses palette colors and readable text pairs.
  5. Harmony: the neutral ramp runs steadily from background to text,
     accents stay distinct, and the pairs that carry meaning stay distinct
     for protanopia, deuteranopia and tritanopia.
  6. Low glare and low blue: text on dark is not too bright, and backgrounds
     and body text stay warm enough to limit the blue light given off.

Run after tools/build.py.  Exits non-zero on any failure.
Usage: python3 tools/check.py
"""

import json
import math
import os
import plistlib
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import chrome  # noqa: E402
import colorspace  # noqa: E402
import palette  # noqa: E402
import terminals  # noqa: E402
import variants  # noqa: E402
import vscode  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Pairs that sit side by side in code or carry a signal, as (a, b, label).
# They must stay apart under every simulated color-vision deficiency.
CVD_PAIRS = [
    ("ochre", "cinnabar", "keyword or warning vs error"),
    ("ochre", "verdigris", "keyword vs function"),
    ("ochre", "lichen", "keyword vs string"),
    ("verdigris", "lichen", "function vs string"),
    ("verdigris", "woad", "function vs type"),
    ("lichen", "madder", "string vs number"),
    ("lichen", "sienna", "string vs escape"),
    ("sienna", "cinnabar", "search match or escape vs error"),
    ("madder", "cinnabar", "number vs error"),
    ("cinnabar", "lichen", "removed vs added text"),
    ("cinnabar-soft", "lichen-soft", "removed vs added gutter"),
]
CVD_MIN = 0.045
DIFF_TINT_MIN = 0.03      # removed vs added line backgrounds
ACCENT_MIN = 0.070        # any two accents, normal vision
COMMENT_MIN = 0.060       # any accent and comments, which are also italic

# VS Code highlights that sit behind text; all text on them needs 4.5:1.
HIGHLIGHTS = [
    "editor.selectionBackground", "editor.inactiveSelectionBackground",
    "editor.selectionHighlightBackground", "editor.wordHighlightBackground",
    "editor.wordHighlightStrongBackground", "editor.findMatchBackground",
    "editor.findMatchHighlightBackground", "editor.lineHighlightBackground",
    "editorBracketMatch.background", "diffEditor.insertedTextBackground",
    "diffEditor.removedTextBackground",
]
# VS Code controls and the surface behind them; these need 3:1.
CONTROLS = [
    ("focusBorder", "bg"), ("focusBorder", "ui-panel"), ("list.focusOutline", "ui-panel"),
    ("input.border", "ui-panel"), ("input.border", "bg-hl"), ("dropdown.border", "bg-hl"),
    ("checkbox.border", "bg-hl"), ("editorCursor.foreground", "bg"),
    ("editor.findMatchBorder", "bg"), ("editor.wordHighlightStrongBorder", "bg"),
    ("editorBracketMatch.border", "bg"), ("tab.activeBorderTop", "bg"),
]
# Limits a variant may override with its "limits" field.
#   fg, fg-dim, comment-text   least contrast on the editor background
#   accent     least contrast for every accent on the editor background
#   highlight  least contrast for text on selections, matches and diffs
#   glare      most contrast for text on dark: more looks like it glows
#   blue       most linear blue (0 to 1; white is 1) for (background, body
#              text, accent)
LIMITS = {
    "dark": {"fg": 9, "fg-dim": 6, "comment-text": 5.5, "accent": 5.5, "highlight": 4.5,
             "glare": {"fg": 9.6, "fg-bright": 11.5}, "blue": (0.03, 0.40, 0.46)},
    "light": {"fg": 9, "fg-dim": 6, "comment-text": 5.5, "accent": 5.5, "highlight": 4.5,
              "glare": {}, "blue": (0.35, 0.03, 0.22)},
}
# Surfaces that text always sits on; anything else is a highlight.
SURFACES = {"bg", "bg-deep", "bg-hl", "bg-raised", "ui-panel"}

# Minimum contrast, as (role, background role, ratio).
CONTRAST = [
    ("faint", "bg", 4.5), ("doc-text", "bg", 4.5), ("property-text", "bg", 6),
    ("ui-text", "ui-panel", 6), ("ui-label", "bg-deep", 4.5),
    ("ui-muted", "ui-panel", 4.5), ("ui-muted", "bg-deep", 4.5),
    ("ui-disabled", "ui-panel", 3),
    ("ui-on-accent", "ochre", 4.5), ("ui-on-accent", "ui-accent", 4.5),
]
TERMINAL_CONTRAST = 4.4   # terminal colors, on the terminal background
TERMINAL_BLACK = 2        # black and white may be dim but not invisible

# (role, Emacs face, VS Code scope).  The scope is a typical grammar scope
# for that role; the check resolves it the way TextMate does (longest
# matching selector wins).
ROLES = [
    ("comment", "font-lock-comment-face", "comment.line.double-slash.js"),
    ("doc comment", "font-lock-doc-face", "comment.block.documentation.js"),
    ("doc markup", "font-lock-doc-markup-face", "storage.type.class.jsdoc"),
    ("keyword", "font-lock-keyword-face", "keyword.control.flow.python"),
    ("function name", "font-lock-function-name-face", "entity.name.function.python"),
    ("function call", "font-lock-function-call-face", "meta.function-call.generic.python"),
    ("variable declaration", "font-lock-variable-name-face", "variable.other.readwrite.ts"),
    ("variable use", "font-lock-variable-use-face", "variable.other.readwrite.ts"),
    ("parameter", "font-lock-variable-name-face", "variable.parameter.ts"),
    ("property", "font-lock-property-name-face", "variable.other.property.ts"),
    ("type", "font-lock-type-face", "entity.name.type.class.ts"),
    ("constant", "font-lock-constant-face", "constant.language.boolean.true.ts"),
    ("number", "font-lock-number-face", "constant.numeric.decimal.ts"),
    ("string", "font-lock-string-face", "string.quoted.double.ts"),
    ("escape", "font-lock-escape-face", "constant.character.escape.ts"),
    ("builtin", "font-lock-builtin-face", "support.function.builtin.python"),
    ("preprocessor", "font-lock-preprocessor-face", "keyword.control.directive.include.c"),
    ("operator", "font-lock-operator-face", "keyword.operator.arithmetic.ts"),
    ("negation", "font-lock-negation-char-face", "keyword.operator.logical.ts"),
    ("bracket", "font-lock-bracket-face", "punctuation.definition.block.ts"),
    ("delimiter", "font-lock-delimiter-face", "punctuation.separator.comma.ts"),
    ("regexp construct", "font-lock-regexp-grouping-construct",
     "keyword.operator.quantifier.regexp"),
    ("annotation", "c-annotation-face", "storage.type.annotation.java"),
    ("html tag", "nxml-element-local-name", "entity.name.tag.html"),
    ("html attribute", "nxml-attribute-local-name", "entity.other.attribute-name.html"),
    ("web-mode tag", "web-mode-html-tag-face", "entity.name.tag.html"),
    ("web-mode attribute", "web-mode-html-attr-name-face", "entity.other.attribute-name.html"),
    ("css selector", "css-selector", "entity.other.attribute-name.class.css"),
    ("css property", "css-property", "support.type.property-name.css"),
    ("markdown heading", "markdown-header-face", "markup.heading.markdown"),
    ("markdown bold", "markdown-bold-face", "markup.bold.markdown"),
    ("markdown italic", "markdown-italic-face", "markup.italic.markdown"),
    ("markdown code", "markdown-inline-code-face", "markup.inline.raw.string.markdown"),
    ("markdown link", "markdown-link-face", "string.other.link.title.markdown"),
    ("markdown quote", "markdown-blockquote-face", "markup.quote.markdown"),
    ("markdown list", "markdown-list-face", "punctuation.definition.list.begin.markdown"),
    ("html entity", "nxml-entity-ref-name", "constant.character.entity.named.html"),
    ("html entity", "web-mode-html-entity-face", "constant.character.entity.named.html"),
    ("org heading 1", "org-level-1", "markup.heading.markdown"),
    ("org heading 2", "org-level-2", "markup.heading.markdown"),
    ("org heading 3", "org-level-3", "markup.heading.markdown"),
    ("org code", "org-code", "markup.inline.raw.string.markdown"),
    ("org verbatim", "org-verbatim", "markup.inline.raw.string.markdown"),
    ("diff range", "diff-hunk-header", "meta.diff.range.unified"),
    ("magit diff range", "magit-diff-hunk-heading", "meta.diff.range.unified"),
    ("diff added", "diff-indicator-added", "markup.inserted.diff"),
    ("diff removed", "diff-indicator-removed", "markup.deleted.diff"),
    ("conf key", "font-lock-variable-name-face", "keyword.other.definition.ini"),
    ("conf section", "font-lock-type-face", "entity.name.section.group-title.ini"),
    ("env key", "font-lock-variable-name-face", "variable.key.dotenv"),
    ("commit summary", "git-commit-summary", "meta.scope.subject.git-commit"),
    ("rebase action", "git-rebase-action", "support.function.git-rebase"),
    ("rebase hash", "git-rebase-hash", "constant.sha.git-rebase"),
    ("elisp keyword symbol", "font-lock-builtin-face", "constant.other.keyword.elisp"),
    ("elisp quoted symbol", "highlight-quoted-symbol", "constant.other.symbol.lisp"),
    ("link", "link", "markup.underline.link.markdown"),
]
# Scope stacks that VS Code's bundled grammars give real code, outermost
# first, as (language, code, stack, role).  Languages name the same thing
# differently, so each needs its own case.
LANGUAGES = [
    # Types, built in or not
    ("Go", "string", "storage.type.string.go", "woad"),
    ("Go", "int", "storage.type.numeric.go", "woad"),
    ("Go", "bool", "storage.type.boolean.go", "woad"),
    ("Go", "error", "storage.type.error.go", "woad"),
    ("Rust", "str", "storage.type.primitive.rust", "woad"),
    ("Rust", "u32", "storage.type.numeric.rust", "woad"),
    ("Java", "int", "storage.type.primitive.java", "woad"),
    ("Java", "String", "storage.type.java", "woad"),
    ("Java", "List<String>", "storage.type.generic.java", "woad"),
    ("Java", "java.util", "storage.modifier.import.java", "woad"),
    ("C", "int", "storage.type.built-in.primitive.c", "woad"),
    ("C", "size_t", "storage.type.built-in.c", "woad"),
    ("C++", "bool", "storage.type.primitive.cpp storage.type.built-in.primitive.cpp", "woad"),
    ("C#", "int", "keyword.type.int.cs", "woad"),
    ("PHP", "string", "keyword.other.type.php", "woad"),
    ("PowerShell", "[int]", "storage.type.powershell", "woad"),
    ("Python", "int", "support.type.python", "woad"),
    ("TypeScript", "boolean", "support.type.primitive.tsx", "woad"),
    ("Swift", "Int", "support.type.swift", "woad"),
    ("Dart", "int", "support.class.dart", "woad"),
    # Words that declare things stay keywords
    ("Go", "type", "keyword.type.go", "ochre"),
    ("Go", "func", "keyword.function.go", "ochre"),
    ("Rust", "let", "keyword.other.rust storage.type.rust", "ochre"),
    ("Java", "class", "storage.modifier.java", "ochre"),
    ("C", "struct", "storage.type.struct.c", "ochre"),
    ("C#", "var", "storage.type.var.cs", "ochre"),
    ("Python", "def", "storage.type.function.python", "ochre"),
    ("TypeScript", "const", "storage.type.tsx", "ochre"),
    ("PHP", "function", "storage.type.function.php", "ochre"),
    # Names
    ("TypeScript", "const x", "variable.other.constant.tsx", "fg"),
    ("JavaScript", "const x", "variable.other.constant.js", "fg"),
    ("TypeScript", "const f = () =>", "variable.other.constant.tsx entity.name.function.tsx",
     "verdigris"),
    ("TypeScript", "a.length", "support.variable.property.tsx", "property-text"),
    ("Java", "this.n", "variable.other.object.property.java", "property-text"),
    # Config keys
    ("YAML", "key:", "string.unquoted.plain.yaml entity.name.tag.yaml", "property-text"),
    ("JSON", '"key":', "string.json support.type.property-name.json", "property-text"),
    ("CSS", "margin:", "support.type.property-name.css", "property-text"),
    ("YAML", "value", "string.unquoted.plain.out.yaml", "lichen"),
    # Operators: symbols are dim, words are keywords
    ("TypeScript", "&&", "keyword.operator.logical.tsx", "fg-dim"),
    ("Go", "!", "keyword.operator.logical.go", "fg-dim"),
    ("Shell", "&&", "keyword.operator.logical.shell", "fg-dim"),
    ("Python", "and", "keyword.operator.logical.python", "ochre"),
    ("TypeScript", "typeof", "keyword.operator.expression.typeof.tsx", "ochre"),
    # A number and its unit are one value
    ("CSS", "px", "constant.numeric.css keyword.other.unit.px.css", "madder"),
    ("CSS", "%", "constant.numeric.css keyword.other.unit.percentage.css", "madder"),
    ("CSS", "#eab358", "constant.other.color.rgb-value.hex.css", "madder"),
    # Code inside strings is colored as code
    ("TypeScript", "${a.length}", "string.template.tsx meta.template.expression.tsx "
     "meta.embedded.line.tsx support.variable.property.tsx", "property-text"),
    ("TypeScript", "${a}", "string.template.tsx meta.template.expression.tsx", "fg"),
    ("Ruby", "#{a}", "string.quoted.double.interpolated.ruby meta.embedded.line.ruby source.ruby",
     "fg"),
    ("C#", "{n}", "string.quoted.double.cs meta.embedded.interpolation.cs", "fg"),
    ("Swift", "\\(b.", "string.quoted.double.single-line.swift meta.embedded.line.swift", "fg"),
    ("HTML", "<!DOCTYPE", "meta.tag.metadata.doctype.html entity.name.tag.html", "comment"),
    ("HTML", "<a", "meta.tag.inline.a.start.html entity.name.tag.html", "ochre"),
    ("TypeScript", "/a/g", "string.regexp.tsx keyword.other.tsx", "sienna"),
]

# (idea, Emacs face, attribute, VS Code color).  These must share a palette
# color; its step (tint, soft, ...) and alpha may differ to suit the editor.
UI_ROLES = [
    ("selection", "region", "background", "editor.selectionBackground"),
    ("terminal selection", "region", "background", "terminal.selectionBackground"),
    ("current match", "isearch", "background", "editor.findMatchBackground"),
    ("other matches", "lazy-highlight", "background", "editor.findMatchHighlightBackground"),
    ("match border", "isearch", "background", "editor.findMatchBorder"),
    ("listed match", "match", "background", "peekViewResult.matchHighlightBackground"),
    ("filter match", "orderless-match-face-0", "foreground", "list.highlightForeground"),
    ("completion match", "company-tooltip-common", "foreground",
     "editorSuggestWidget.highlightForeground"),
    ("matching bracket", "show-paren-match", "foreground", "editorBracketMatch.border"),
    ("added mark", "diff-hl-insert", "background", "editorGutter.addedBackground"),
    ("changed mark", "diff-hl-change", "background", "editorGutter.modifiedBackground"),
    ("deleted mark", "diff-hl-delete", "background", "editorGutter.deletedBackground"),
    ("tab strip", "tab-bar", "background", "editorGroupHeader.tabsBackground"),
    ("inactive tab", "tab-bar-tab-inactive", "background", "tab.inactiveBackground"),
    ("active tab", "tab-line-tab-current", "background", "tab.activeBackground"),
    ("current line", "hl-line", "background", "editor.lineHighlightBackground"),
    ("symbol read", "lsp-face-highlight-read", "background", "editor.wordHighlightBackground"),
    ("symbol write", "lsp-face-highlight-write", "background",
     "editor.wordHighlightStrongBackground"),
    ("cursor", "cursor", "background", "editorCursor.foreground"),
    ("line number", "line-number", "foreground", "editorLineNumber.foreground"),
    ("current line number", "line-number-current-line", "foreground",
     "editorLineNumber.activeForeground"),
    ("error", "error", "foreground", "editorError.foreground"),
    ("warning", "warning", "foreground", "editorWarning.foreground"),
    ("link", "link", "foreground", "textLink.foreground"),
    ("inline code", "markdown-inline-code-face", "foreground", "textPreformat.foreground"),
    ("operator icon", "font-lock-operator-face", "foreground", "symbolIcon.operatorForeground"),
    ("function icon", "font-lock-function-name-face", "foreground",
     "symbolIcon.functionForeground"),
    ("type icon", "font-lock-type-face", "foreground", "symbolIcon.classForeground"),
]

# (semantic token, grammar scope): language servers must not recolor code.
SEMANTIC = [
    ("function", "entity.name.function"), ("method", "entity.name.function"),
    ("macro", "entity.name.function.macro"), ("class", "entity.name.type.class"),
    ("type", "entity.name.type"), ("namespace", "entity.name.namespace"),
    ("enumMember", "variable.other.enummember"), ("property", "variable.other.property"),
    ("variable", "variable.other.readwrite"), ("parameter", "variable.parameter"),
    ("variable.readonly", "variable.other.constant.go"),
    ("variable.readonly:typescript", "variable.other.constant.ts"),
    ("keyword", "keyword.control"), ("string", "string.quoted"), ("number", "constant.numeric"),
    ("regexp", "string.regexp"), ("operator", "keyword.operator"), ("comment", "comment.line"),
    ("comment.documentation", "comment.block.documentation"),
]


# Emacs faces that only draw lines, dots or fills, not text to read.
DECORATIVE = re.compile(r"^(cursor|vertical-border|window-divider|fill-column|separator-line|"
                        r"line-number-minor|whitespace-|highlight-indent|ansi-color-)")


def emacs_pairs():
    """(face, text role, background role) for every Emacs face with text."""
    text = open(os.path.join(ROOT, "emacs", "ochre-theme-common.el")).read()
    body = text[text.index("(defconst ochre-theme-common-faces"):text.index('"Face specs')]
    pairs = []
    for face, spec in re.findall(r"\n    \(([\w-]+)([^\n]*(?:\n {10,}[^\n]*)*)", body):
        spec = re.sub(r":(?:box|underline) \([^)]*\)", "", spec)
        fg = re.search(r":foreground ([\w-]+)", spec)
        bg = re.search(r":background ([\w-]+)", spec)
        if DECORATIVE.match(face) or not (fg or bg):
            continue
        pair = (fg[1] if fg else "fg", bg[1] if bg else "bg")
        if pair[0] != pair[1]:           # same color twice is a solid block
            pairs.append((face, *pair))
    return pairs


def over(color, bg):
    """A #RRGGBB or #RRGGBBAA color drawn over an opaque background."""
    a = int(color[7:9], 16) / 255 if len(color) == 9 else 1
    return "#" + "".join(
        f"{round(int(color[i:i + 2], 16) * a + int(bg[i:i + 2], 16) * (1 - a)):02X}"
        for i in (1, 3, 5))


def blue(hex_):
    """Linear blue channel, 0 to 1."""
    c = int(hex_[5:7], 16) / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def emacs_faces():
    """{face: [palette roles in its plist]} from ochre-theme-common.el."""
    text = open(os.path.join(ROOT, "emacs", "ochre-theme-common.el")).read()
    body = text[text.index("(defconst ochre-theme-common-faces"):text.index('"Face specs')]
    faces = {}
    for m in re.finditer(r"^    \(([\w-]+) (.*?)\)$", body, re.M):
        faces[m.group(1)] = m.group(2)
    return faces


def emacs_foreground(faces, face):
    spec = faces.get(face)
    if spec is None:
        return None
    m = re.search(r":foreground ([\w-]+)", spec)
    if m:
        return m.group(1)
    m = re.search(r":inherit ([\w-]+)", spec)
    return emacs_foreground(faces, m.group(1)) if m else "fg"


def vscode_role(rules, scope, p):
    """Palette role of the rule TextMate would pick for a lone scope."""
    best, best_score = None, -1
    for i, r in enumerate(rules):
        for sel in r["scope"]:
            if " " in sel:
                continue  # descendant selectors need a scope stack
            if scope == sel or scope.startswith(sel + "."):
                score = (sel.count(".") + 1, i)
                if score > (best_score if isinstance(best_score, tuple) else (-1, -1)):
                    best, best_score = r, score
    if best is None or "foreground" not in best["settings"]:
        return "fg"
    hex_ = best["settings"]["foreground"]
    return next(k for k, v in p.items() if v == hex_ and not k.startswith("term-"))


def stack_role(rules, stack, p):
    """Palette role of the innermost scope in a stack, as TextMate picks it.

    Each scope takes the most specific rule that matches it; a scope with no
    rule keeps the color of the scope around it.
    """
    def matches(sel, scope):
        return scope == sel or scope.startswith(sel + ".")

    color, scopes = p["fg"], stack.split()
    for depth, scope in enumerate(scopes):
        best = None
        for i, r in enumerate(rules):
            if "foreground" not in r["settings"]:
                continue
            for sel in r["scope"]:
                *parents, last = sel.split()
                outer = iter(reversed(scopes[:depth]))
                if matches(last, scope) and all(any(matches(q, s) for s in outer)
                                                for q in reversed(parents)):
                    score = (last.count("."), len(parents), i)
                    if best is None or score > best[0]:
                        best = (score, r["settings"]["foreground"])
        if best:
            color = best[1]
    return next(k for k, v in p.items() if v == color and not k.startswith("term-"))


def family(role):
    """The palette color behind a role: "ochre-soft" and "ochre/24" -> "ochre"."""
    role = role.partition("/")[0]
    name = role.rpartition("-")[0]
    return name if name in {n for n, _, _ in palette.ACCENTS} else role


def ui_failures(faces):
    """Interface colors that differ between ports."""
    out = []
    for source in sorted({v["vscode_source"] for v in variants.VARIANTS}):
        colors = json.load(open(os.path.join(ROOT, source)))["colors"]
        for idea, face, attr, key in UI_ROLES:
            m = re.search(rf":{attr} ([\w-]+)", faces.get(face, ""))
            e, c = m and m[1], colors.get(key)
            if not e or not c or family(e) != family(c):
                out.append(f"{idea}: Emacs {face}={e}, VS Code {key}={c}")
    strip = re.search(r":background ([\w-]+)", faces["tab-bar"])[1]
    if chrome.COLORS["background_tab"] != strip:
        out.append(f"tab strip: Emacs tab-bar={strip}, Chrome={chrome.COLORS['background_tab']}")
    for v in variants.VARIANTS:
        p = palette.build(v)
        text = open(os.path.join(ROOT, "ghostty", terminals.ghostty_file(v))).read()
        if re.search(r"^selection-background = (#\w+)", text, re.M)[1].upper() != p["region"]:
            out.append(f"{v['id']}: Ghostty selection is not region")
    return out


def main():
    faces = emacs_faces()
    failures = ui_failures(faces)
    print(f"Checked {len(UI_ROLES)} interface colors across Emacs, VS Code, Ghostty and Chrome")
    for v in variants.VARIANTS:
        p = palette.build(v)
        limits = {**LIMITS[v["kind"]], **v.get("limits", {})}
        on_highlight = limits["highlight"]
        if v.get("vscode_source"):
            theme = json.load(open(os.path.join(ROOT, "vscode", "themes", vscode.file_name(v))))
        else:
            theme = vscode.theme(v, p)
        rules = theme["tokenColors"]

        # 1. Syntax roles agree across editors.
        for role, face, scope in ROLES:
            e = emacs_foreground(faces, face)
            c = vscode_role(rules, scope, p)
            if e is None:
                failures.append(f"{v['id']}: Emacs has no face {face} ({role})")
            elif e != c and p.get(e) != p.get(c):
                failures.append(f"{v['id']}: {role}: Emacs {face}={e}, VS Code {scope}={c}")

        for lang, code, stack, want in LANGUAGES:
            got = stack_role(rules, stack, p)
            if p[got] != p[want]:
                failures.append(f"{v['id']}: {lang} {code} is {got}, not {want}")

        for token, scope in SEMANTIC:
            s = theme["semanticTokenColors"].get(token)
            s = s["foreground"] if isinstance(s, dict) else s
            role = vscode_role(rules, scope, p)
            if s != p[role]:
                failures.append(f"{v['id']}: semantic {token} is {s}, but {scope} is {role}")

        # 2. Terminal colors agree across every port.
        keys = palette.terminal_keys()
        expected = [p[k].upper() for k in keys]
        vs = [theme["colors"][f"terminal.ansi{'Bright' if i > 7 else ''}"
                              f"{palette.TERMINAL[i % 8][0].capitalize()}"].upper()
              for i in range(16)]
        gh_text = open(os.path.join(ROOT, "ghostty", terminals.ghostty_file(v))).read()
        gh = [m.upper() for m in re.findall(r"^palette = \d+=(#\w+)", gh_text, re.M)]
        it = plistlib.load(open(os.path.join(ROOT, "iterm", terminals.iterm_file(v)), "rb"))
        itc = ["#" + "".join(f"{round(it[f'Ansi {i} Color'][c] * 255):02X}"
                             for c in ("Red Component", "Green Component", "Blue Component"))
               for i in range(16)]
        el_text = open(os.path.join(ROOT, "emacs", f"{v['theme']}-theme.el")).read()
        el = [re.search(rf'\({re.escape(k)}\s+\. "(#\w+)"\)', el_text).group(1).upper()
              for k in keys]
        for name, got in (("VS Code", vs), ("Ghostty", gh), ("iTerm2", itc), ("Emacs", el)):
            if got != expected:
                failures.append(f"{v['id']}: {name} terminal colors differ from palette")
        term_bg = terminals.ui(v, p, "background")
        if theme["colors"]["terminal.background"] != term_bg:
            failures.append(f"{v['id']}: VS Code terminal background differs from Ghostty's")

        # 3. Contrast targets.
        targets = [(a, p[a], b, p[b], lo) for a, b, lo in CONTRAST]
        targets += [(n, p[n], "bg", p["bg"], limits[n]) for n in ("fg", "fg-dim", "comment-text")]
        targets.append(("comment-text", p["comment-text"], "bg-hl", p["bg-hl"],
                        limits["comment-text"] - 0.5))
        for name, _, _ in palette.ACCENTS:
            targets.append((name, p[name], "bg", p["bg"], limits["accent"]))
            targets.append((f"{name}-strong", p[f"{name}-strong"],
                            f"{name}-muted", p[f"{name}-muted"], 4.5))
            targets.append((name, p[name], "bg-hl", p["bg-hl"], 4.5))
            targets.append((name, p[name], f"{name}-tint", p[f"{name}-tint"], on_highlight))
        text = [n for n, _, _ in palette.ACCENTS] + ["fg", "fg-dim", *palette.SYNTAX_TEXT]
        for key in HIGHLIGHTS:
            shade = over(theme["colors"][key], p["bg"])
            targets += [(n, p[n], key, shade, 4.5 if key == "editor.lineHighlightBackground"
                         else on_highlight) for n in text]
        targets += [(f"Emacs {face} ({a})", p[a], b, p[b], 4.5 if b in SURFACES else on_highlight)
                    for face, a, b in emacs_pairs()]
        targets += [(n, p[n], "region", p["region"], on_highlight) for n in text]
        for key, bg in CONTROLS:
            targets.append((key, over(theme["colors"][key], p[bg]), bg, p[bg], 3))
        for k in keys:
            lo = TERMINAL_BLACK if k.endswith(("black", "white")) else TERMINAL_CONTRAST
            targets.append((k, p[k], "terminal background", term_bg, lo))
        for a, ah, b, bh, lo in targets:
            r = colorspace.contrast(ah, bh)
            if r < lo:
                failures.append(f"{v['id']}: {a} on {b} is {r:.2f}:1 < {lo}")

        # 5. Harmony.
        # Window chrome is darker than the editor; from the editor on, each
        # step moves toward the text (bg-hl and bg-raised may be equal).
        light = [colorspace.oklch_of(p[role])[0] for role in palette.NEUTRAL_ROLES]
        if light[0] >= light[1]:
            failures.append(f"{v['id']}: bg-deep is not darker than bg")
        sign = 1 if v["kind"] == "dark" else -1
        for role, prev, cur in zip(palette.NEUTRAL_ROLES[2:], light[1:], light[2:]):
            if (cur - prev) * sign < 0 or (cur == prev and role != "bg-raised"):
                failures.append(f"{v['id']}: neutral {role} does not move toward the text")
        names = [n for n, _, _ in palette.ACCENTS]
        for n in names:
            if colorspace.delta_e(p[n], p["fg"]) < ACCENT_MIN:
                failures.append(f"{v['id']}: {n} is too close to plain text")
            if colorspace.delta_e(p[n], p["comment-text"]) < COMMENT_MIN:
                failures.append(f"{v['id']}: {n} is too close to comments")
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if colorspace.delta_e(p[a], p[b]) < ACCENT_MIN:
                    failures.append(f"{v['id']}: {a} and {b} are too close "
                                    f"({colorspace.delta_e(p[a], p[b]):.3f})")
            if colorspace.oklch_of(p[f"{a}-muted"])[1] <= colorspace.oklch_of(p[f"{a}-tint"])[1]:
                failures.append(f"{v['id']}: {a}-muted is not stronger than {a}-tint")
            if colorspace.delta_e(p[a], p["fg-dim"]) < COMMENT_MIN:
                failures.append(f"{v['id']}: {a} is too close to operators")
        for a, b, label in CVD_PAIRS:
            for kind in colorspace.CVD:
                d = math.dist(colorspace.simulate(p[a], kind), colorspace.simulate(p[b], kind))
                if d < CVD_MIN:
                    failures.append(f"{v['id']}: {label} ({a}/{b}) is {d:.3f} for {kind}")
        for kind in colorspace.CVD:
            d = math.dist(colorspace.simulate(p["cinnabar-tint"], kind),
                          colorspace.simulate(p["lichen-tint"], kind))
            if d < DIFF_TINT_MIN:
                failures.append(f"{v['id']}: diff line backgrounds are {d:.3f} for {kind}")

        # 6. Low glare and low blue.
        for n, hi in limits["glare"].items():
            if palette.ratio(p, n) > hi:
                failures.append(f"{v['id']}: {n} is {palette.ratio(p, n):.2f}:1 > {hi}, too glaring")
        bg_max, fg_max, accent_max = limits["blue"]
        for n, hi in [("bg", bg_max), ("fg", fg_max),
                      *((n, accent_max) for n in names)]:
            if blue(p[n]) > hi:
                failures.append(f"{v['id']}: {n} blue is {blue(p[n]):.3f} > {hi}")

        # 4. Chrome theme.
        cpath = os.path.join(ROOT, "chrome", chrome.folder(v), "manifest.json")
        colors = json.load(open(cpath))["theme"]["colors"]
        hexes = {k: "#" + "".join(f"{c:02X}" for c in rgb) for k, rgb in colors.items()}
        for key, role in chrome.COLORS.items():
            if hexes.get(key) != p[role]:
                failures.append(f"{v['id']}: Chrome {key} is not {role}")
        for text, bg, lo in chrome.CONTRAST:
            if chrome.COLORS[text] in ("fg", "fg-dim"):    # body text follows the variant
                lo = min(lo, limits[chrome.COLORS[text]])
            r = colorspace.contrast(hexes[text], hexes[bg])
            if r < lo:
                failures.append(f"{v['id']}: Chrome {text} on {bg} is {r:.2f}:1 < {lo}")

        print(f"{v['label']}: checked {len(ROLES)} syntax roles, "
              f"{len(LANGUAGES)} cases in {len({c[0] for c in LANGUAGES})} languages, 16 terminal colors "
              f"in 4 ports, {len(targets)} contrast targets, "
              f"{len(chrome.CONTRAST)} Chrome contrast pairs, "
              f"{len(CVD_PAIRS) + 1} pairs under 3 color-vision deficiencies")

    for f in failures:
        print("FAIL", f)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
