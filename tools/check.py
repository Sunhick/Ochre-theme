#!/usr/bin/env python3
"""Consistency checks across every Loam port.

  1. Each syntax role gets the same palette role in Emacs and VS Code.
  2. Emacs, VS Code, Ghostty and iTerm2 use the same 16 terminal colors.
  3. Contrast stays within the design targets.

Run after tools/build.py.  Exits non-zero on any failure.
Usage: python3 tools/check.py
"""

import json
import os
import plistlib
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import palette  # noqa: E402
import terminals  # noqa: E402
import variants  # noqa: E402
import vscode  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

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
    ("variable declaration", "font-lock-variable-name-face", "variable.other.constant.ts"),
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


def emacs_faces():
    """{face: [palette roles in its plist]} from loam-common.el."""
    text = open(os.path.join(ROOT, "emacs", "loam-common.el")).read()
    body = text[text.index("(defconst loam-common-faces"):text.index('"Face specs')]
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


def main():
    failures = []
    faces = emacs_faces()
    for v in variants.VARIANTS:
        p = palette.build(v)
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
        if theme["colors"]["terminal.background"] != p["bg-deep"]:
            failures.append(f"{v['id']}: VS Code terminal background is not bg-deep")

        # 3. Contrast targets.
        for name, lo in [("fg", 10), ("fg-dim", 7), ("comment", 4.5), ("faint", 3)]:
            if palette.ratio(p, name) < lo:
                failures.append(f"{v['id']}: {name} contrast {palette.ratio(p, name):.2f} < {lo}")
        for name, _, _ in palette.ACCENTS:
            lo = 6 if name == "rose" else 7
            if palette.ratio(p, name) < lo:
                failures.append(f"{v['id']}: {name} contrast {palette.ratio(p, name):.2f} < {lo}")

        print(f"{v['label']}: checked {len(ROLES)} syntax roles, 16 terminal colors "
              f"in 4 ports, {4 + len(palette.ACCENTS)} contrast targets")

    for f in failures:
        print("FAIL", f)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
