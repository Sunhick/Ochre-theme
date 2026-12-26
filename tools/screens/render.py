#!/usr/bin/env python3
"""Render README screenshots for Emacs, VS Code and Ghostty.

Each image is drawn from the tool's real output, not hand-picked colors:

  Emacs    GUI Emacs (as a daemon, invisible frame) loads the theme,
           fontifies samples/notes.el and reports the colors it draws
           (emacs-export.el).
  VS Code  VS Code's own TextMate engine and bundled grammars tokenize
           samples/inventory.py with the generated theme
           (vscode-tokens.mjs); window chrome uses the theme's workbench
           colors.
  Ghostty  Real git and ls commands run in a throwaway repository; their
           ANSI output is mapped through the generated Ghostty theme.

Each scene is laid out as HTML and captured with headless Chrome.

Usage:  cd tools/screens && npm install && python3 render.py
Needs:  Emacs.app, Visual Studio Code.app and Google Chrome.app.
"""

import html
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True

import terminals  # noqa: E402
import variants  # noqa: E402
import vscode as vscode_gen  # noqa: E402

EMACS = "/Applications/Emacs.app/Contents/MacOS/emacs"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONT = "'Iosevka Comfy', 'Iosevka', 'SF Mono', Menlo, monospace"
WIDTH, HEIGHT, SCALE = 1280, 800, 2


def esc(s):
    return html.escape(s, quote=False)


def span(text, fg=None, bold=False, italic=False, underline=False, strike=False, bg=None):
    style = []
    if fg:
        style.append(f"color:{fg}")
    if bg:
        style.append(f"background:{bg}")
    if bold:
        style.append("font-weight:700")
    if italic:
        style.append("font-style:italic")
    deco = [d for d, on in (("underline", underline), ("line-through", strike)) if on]
    if deco:
        style.append("text-decoration:" + " ".join(deco))
    return f'<span style="{";".join(style)}">{esc(text)}</span>' if style else esc(text)


def page(body, bg, extra_css=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;background:transparent}}
body{{width:{WIDTH}px;height:{HEIGHT}px;display:flex;align-items:center;justify-content:center;
     font-family:{FONT};font-size:13.5px;line-height:19px;-webkit-font-smoothing:antialiased}}
.win{{width:{WIDTH - 48}px;height:{HEIGHT - 48}px;max-height:{HEIGHT - 48}px;border-radius:12px;overflow:hidden;
     display:flex;flex-direction:column;background:{bg};
     box-shadow:0 18px 50px rgba(0,0,0,.45),0 0 0 1px rgba(0,0,0,.35)}}
.title{{height:30px;flex:none;display:flex;align-items:center;position:relative;
       font-family:-apple-system,'SF Pro Text',sans-serif;font-size:13px}}
.lights{{display:flex;gap:8px;padding-left:14px}}
.lights i{{width:12px;height:12px;border-radius:50%;display:block}}
.ttl{{position:absolute;left:0;right:0;text-align:center;pointer-events:none}}
pre{{margin:0;font:inherit;white-space:pre}}
{extra_css}
</style></head><body>{body}</body></html>"""


def lights():
    return ('<div class="lights"><i style="background:#FF5F57"></i>'
            '<i style="background:#FEBC2E"></i><i style="background:#28C840"></i></div>')


def capture(html_text, out_png):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html_text)
        src = f.name
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={WIDTH},{HEIGHT}",
                    f"--force-device-scale-factor={SCALE}",
                    "--default-background-color=00000000",
                    f"--screenshot={out_png}", "file://" + src],
                   check=True, capture_output=True)
    os.unlink(src)
    print("wrote", os.path.relpath(out_png, ROOT))


# --- Emacs -----------------------------------------------------------------

def emacs_scene(variant):
    sample = os.path.join(HERE, "samples", "notes.el")
    out = tempfile.mktemp(suffix=".json")
    subprocess.run([EMACS, "-Q", "--fg-daemon=ochre-screens",
                    "-l", os.path.join(HERE, "emacs-export.el"),
                    os.path.join(ROOT, "emacs"), variant["theme"], sample, out],
                   check=True, capture_output=True, timeout=60)
    data = json.load(open(out))
    os.unlink(out)
    c = data["colors"]
    lines = data["lines"]
    current = 24  # 1-based line with the cursor
    cursor_col = 14
    width = len(str(len(lines))) + 1
    rows = []
    for n, runs in enumerate(lines, 1):
        is_cur = n == current
        num = span(str(n).rjust(width) + " ",
                   c["line-number-current"] if is_cur else c["line-number"],
                   bold=is_cur, bg=c["line-number-current-bg"] if is_cur else None)
        parts, col = [], 0
        for text, fg, bold, italic in runs:
            if is_cur and col <= cursor_col < col + len(text):
                k = cursor_col - col
                parts.append(span(text[:k], fg, bold, italic))
                parts.append(span(text[k], c["bg"], bold, italic, bg=c["cursor"]))
                parts.append(span(text[k + 1:], fg, bold, italic))
            else:
                parts.append(span(text, fg, bold, italic))
            col += len(text)
        line_bg = f"background:{c['hl-line']}" if is_cur else ""
        rows.append(f'<div style="{line_bg}">{num}{"".join(parts) or " "}</div>')
    mode_line = (
        f'<div style="background:{c["mode-line-bg"]};color:{c["mode-line-fg"]};'
        f'border-top:1px solid {c["mode-line-border"]};border-bottom:1px solid {c["mode-line-border"]};'
        f'padding:1px 8px;flex:none"><pre>'
        + span(" U:**-  ") + span(data["file"], c["buffer-id"], bold=True)
        + span(f"    All  L{current}    ") + span(f"({data['mode']})", c["mode-line-emphasis"])
        + "</pre></div>")
    echo = (f'<div style="padding:2px 8px;flex:none"><pre>'
            + span("Note: ", c["prompt"], bold=True) + span("Pick up the new theme screenshots", c["fg"])
            + "</pre></div>")
    body = (f'<div class="win" style="color:{c["fg"]}">'
            f'<div class="title" style="background:{c["inactive-bg"]};color:{c["shadow"]}">'
            f'{lights()}<div class="ttl">{esc(data["file"])}</div></div>'
            f'<div style="flex:1;overflow:hidden;padding:6px 0 0 0"><pre>{"".join(rows)}</pre></div>'
            f'{mode_line}{echo}</div>')
    return page(body, c["bg"])


# --- VS Code ---------------------------------------------------------------

class Workbench(dict):
    """Theme colors with VS Code-like fallbacks for keys a theme omits."""

    ALIASES = {
        "activityBar.activeBorder": ["tab.activeBorderTop", "focusBorder"],
        "commandCenter.background": ["input.background", "titleBar.activeBackground"],
        "commandCenter.foreground": ["titleBar.activeForeground"],
        "commandCenter.border": ["input.border", "titleBar.border"],
        "statusBarItem.remoteBackground": ["button.background", "statusBar.background"],
        "statusBarItem.remoteForeground": ["button.foreground", "statusBar.foreground"],
        "breadcrumb.background": ["editor.background"],
        "panelTitle.inactiveForeground": ["tab.inactiveForeground"],
        "sideBarTitle.foreground": ["sideBar.foreground"],
        "titleBar.border": ["activityBar.border"],
        "statusBar.border": ["activityBar.border"],
        "tab.activeBorderTop": ["focusBorder"],
    }

    def __missing__(self, key):
        for alt in self.ALIASES.get(key, []):
            if alt in self:
                return self[alt][:7]
        if key.endswith("ackground"):
            return self.get("editor.background", "#000000")[:7]
        if key.lower().endswith("border"):
            return "transparent"
        return self.get("editor.foreground", "#FFFFFF")[:7]


def vscode_scene(variant, theme_path, theme):
    w = Workbench(theme["colors"])
    sample = os.path.join(HERE, "samples", "inventory.py")
    lines = json.loads(subprocess.run(
        ["node", os.path.join(HERE, "vscode-tokens.mjs"), theme_path, "python", sample],
        check=True, capture_output=True, text=True).stdout)
    current, sel = 20, ("limit", 9)
    rows = []
    for n, runs in enumerate(lines, 1):
        is_cur = n == current
        num = span(str(n).rjust(3), w["editorLineNumber.activeForeground"] if is_cur
                   else w["editorLineNumber.foreground"])
        parts = []
        for text, fg, st in runs:
            if is_cur and sel[0] in text:
                i = text.index(sel[0])
                parts.append(span(text[:i], fg, st["bold"], st["italic"]))
                parts.append(span(sel[0], fg, st["bold"], st["italic"],
                                  bg=w["editor.selectionBackground"]))
                parts.append(span(text[i + len(sel[0]):], fg, st["bold"], st["italic"]))
            else:
                parts.append(span(text, fg, st["bold"], st["italic"], st["underline"], st["strike"]))
        bg = f"background:{w['editor.lineHighlightBackground']}" if is_cur else ""
        rows.append(f'<div style="{bg}"><span style="display:inline-block;width:54px;'
                    f'text-align:right;padding-right:22px">{num}</span>{"".join(parts) or " "}</div>')

    def tree_row(label, depth, icon, color, selected=False, deco=""):
        bg = f"background:{w['list.activeSelectionBackground']};" if selected else ""
        fg = w["list.activeSelectionForeground"] if selected else color
        badge = (f'<span style="float:right;padding-right:12px;color:{color}">{deco}</span>'
                 if deco else "")
        return (f'<div style="{bg}padding-left:{12 + depth * 14}px;height:22px;line-height:22px;'
                f'color:{fg}">{badge}<span style="color:{w["icon.foreground"]};'
                f'display:inline-block;width:16px">{icon}</span>{esc(label)}</div>')

    side = w["sideBar.foreground"]
    tree = "".join([
        tree_row("SHOP", 0, "⌄", w["sideBarSectionHeader.foreground"]),
        tree_row("src", 1, "⌄", side),
        tree_row("inventory.py", 2, " ", w["gitDecoration.modifiedResourceForeground"], True, "M"),
        tree_row("orders.py", 2, " ", side),
        tree_row("pricing.py", 2, " ", w["gitDecoration.untrackedResourceForeground"], False, "U"),
        tree_row("tests", 1, "›", side),
        tree_row(".env", 1, " ", side),
        tree_row("pyproject.toml", 1, " ", side),
        tree_row("README.md", 1, " ", w["gitDecoration.addedResourceForeground"], False, "A"),
    ])
    sans = "-apple-system,'SF Pro Text',sans-serif"
    activity = "".join(
        f'<div style="height:48px;display:flex;align-items:center;justify-content:center;'
        f'font-size:20px;color:{w["activityBar.foreground"] if i == 0 else w["activityBar.inactiveForeground"]};'
        f'border-left:2px solid {w["activityBar.activeBorder"] if i == 0 else "transparent"}">{g}</div>'
        for i, g in enumerate(["❐", "⌕", "⑂", "▷", "⊞"]))
    tabs = (
        f'<div style="display:flex;height:35px;background:{w["editorGroupHeader.tabsBackground"]};'
        f'font-family:{sans};font-size:13px">'
        f'<div style="padding:0 16px;line-height:33px;background:{w["tab.activeBackground"]};'
        f'color:{w["tab.activeForeground"]};border-top:2px solid {w["tab.activeBorderTop"]}">'
        f'<span style="color:{w["gitDecoration.modifiedResourceForeground"]}">inventory.py</span>'
        f'&nbsp;&nbsp;<span style="color:{w["tab.inactiveForeground"]}">●</span></div>'
        f'<div style="padding:0 16px;line-height:35px;background:{w["tab.inactiveBackground"]};'
        f'color:{w["tab.inactiveForeground"]};border-right:1px solid {w["tab.border"]}">orders.py</div>'
        f'<div style="padding:0 16px;line-height:35px;background:{w["tab.inactiveBackground"]};'
        f'color:{w["tab.inactiveForeground"]}">README.md</div></div>')
    crumbs = (f'<div style="height:22px;line-height:22px;padding-left:16px;font-family:{sans};'
              f'font-size:12px;color:{w["breadcrumb.foreground"]};background:{w["breadcrumb.background"]}">'
              f'shop › src › inventory.py › <span style="color:{w["breadcrumb.focusForeground"]}">'
              f'Item › needs_reorder</span></div>')
    term_lines = ansi_session(terminal_palette(w), short=True)
    panel = (
        f'<div style="height:170px;flex:none;background:{w["panel.background"]};'
        f'border-top:1px solid {w["panel.border"]};display:flex;flex-direction:column">'
        f'<div style="height:30px;line-height:30px;padding-left:14px;font-family:{sans};font-size:11px;'
        f'letter-spacing:.04em;color:{w["panelTitle.inactiveForeground"]}">PROBLEMS&nbsp;&nbsp;&nbsp;OUTPUT'
        f'&nbsp;&nbsp;&nbsp;<span style="color:{w["panelTitle.activeForeground"]};'
        f'border-bottom:1px solid {w["panelTitle.activeBorder"]};padding-bottom:4px">TERMINAL</span></div>'
        f'<div style="padding:2px 16px;color:{w["terminal.foreground"]};font-size:13px;line-height:19px">'
        f'<pre>{term_lines}</pre></div></div>')
    status = (
        f'<div style="height:22px;line-height:22px;flex:none;display:flex;justify-content:space-between;'
        f'background:{w["statusBar.background"]};color:{w["statusBar.foreground"]};'
        f'border-top:1px solid {w["statusBar.border"]};font-family:{sans};font-size:12px">'
        f'<div><span style="background:{w["statusBarItem.remoteBackground"]};'
        f'color:{w["statusBarItem.remoteForeground"]};padding:0 10px;display:inline-block">⌁</span>'
        f'&nbsp;&nbsp;⑂ main*&nbsp;&nbsp;&nbsp;⊗ 0 ⚠ 1</div>'
        f'<div style="padding-right:12px">Ln {current}, Col 19&nbsp;&nbsp;&nbsp;Spaces: 4&nbsp;&nbsp;&nbsp;'
        f'UTF-8&nbsp;&nbsp;&nbsp;Python 3.12</div></div>')
    body = (
        f'<div class="win" style="color:{w["editor.foreground"]}">'
        f'<div class="title" style="background:{w["titleBar.activeBackground"]};'
        f'color:{w["titleBar.activeForeground"]};border-bottom:1px solid {w["titleBar.border"]}">'
        f'{lights()}<div class="ttl"><span style="background:{w["commandCenter.background"]};'
        f'border:1px solid {w["commandCenter.border"]};border-radius:6px;padding:2px 120px;'
        f'color:{w["commandCenter.foreground"]}">⌕ shop</span></div></div>'
        f'<div style="flex:1;display:flex;min-height:0;overflow:hidden">'
        f'<div style="width:48px;flex:none;background:{w["activityBar.background"]};'
        f'border-right:1px solid {w["activityBar.border"]}">{activity}</div>'
        f'<div style="width:230px;flex:none;background:{w["sideBar.background"]};'
        f'border-right:1px solid {w["sideBar.border"]};font-family:{sans};font-size:13px">'
        f'<div style="height:35px;line-height:35px;padding-left:20px;font-size:11px;letter-spacing:.04em;'
        f'color:{w["sideBarTitle.foreground"]}">EXPLORER</div>{tree}</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;min-width:0;min-height:0;overflow:hidden;'
        f'background:{w["editor.background"]}">{tabs}{crumbs}'
        f'<div style="flex:1;min-height:0;overflow:hidden;padding-top:4px"><pre>{"".join(rows)}</pre></div>'
        f'{panel}</div></div>{status}</div>')
    return page(body, w["editor.background"])


# --- Terminal --------------------------------------------------------------

def terminal_palette(colors):
    """16 ANSI colors from a VS Code theme's terminal.* colors."""
    names = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]
    return ([colors[f"terminal.ansi{n}"] for n in names]
            + [colors[f"terminal.ansiBright{n}"] for n in names])


def ghostty_palette(path):
    text = open(path).read()
    pal = [None] * 16
    for i, c in re.findall(r"^palette = (\d+)=(#\w+)", text, re.M):
        pal[int(i)] = c
    ui = dict(re.findall(r"^([\w-]+) = (#\w+)$", text, re.M))
    return pal, ui


def ansi_to_html(text, pal, fg_default):
    out, fg, bg, bold, dim, italic, under = [], None, None, False, False, False, False
    for part in re.split(r"(\x1b\[[0-9;]*m)", text):
        m = re.fullmatch(r"\x1b\[([0-9;]*)m", part)
        if not m:
            if part:
                color = fg
                if bold and fg is not None and fg in pal[:8]:
                    color = pal[pal.index(fg) + 8]
                out.append(span(part, color or fg_default, bold, italic, under, bg=bg))
            continue
        codes = [int(x) if x else 0 for x in m.group(1).split(";")]
        i = 0
        while i < len(codes):
            k = codes[i]
            if k == 0:
                fg, bg, bold, dim, italic, under = None, None, False, False, False, False
            elif k == 1:
                bold = True
            elif k == 2:
                dim = True
            elif k == 3:
                italic = True
            elif k == 4:
                under = True
            elif k in (22, 23, 24):
                bold, italic, under = (False if k == 22 else bold,
                                       False if k == 23 else italic,
                                       False if k == 24 else under)
            elif 30 <= k <= 37:
                fg = pal[k - 30]
            elif 90 <= k <= 97:
                fg = pal[k - 90 + 8]
            elif k == 39:
                fg = None
            elif 40 <= k <= 47:
                bg = pal[k - 40]
            elif 100 <= k <= 107:
                bg = pal[k - 100 + 8]
            elif k == 49:
                bg = None
            elif k == 38 and codes[i + 1:i + 2] == [5]:
                n = codes[i + 2]
                fg = pal[n] if n < 16 else fg
                i += 2
            i += 1
    return "".join(out)


def run(cmd, cwd, env):
    return subprocess.run(cmd, cwd=cwd, env=env, shell=True, capture_output=True,
                          text=True, check=True).stdout


def ansi_session(pal, short=False):
    """Run real git/ls commands in a throwaway repo; return HTML lines."""
    repo = tempfile.mkdtemp(prefix="ochre-shop-")
    env = dict(os.environ, GIT_AUTHOR_NAME="Ada", GIT_AUTHOR_EMAIL="ada@example.com",
               GIT_COMMITTER_NAME="Ada", GIT_COMMITTER_EMAIL="ada@example.com",
               GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null",
               CLICOLOR_FORCE="1", LSCOLORS="exfxcxdxbxegedabagacad", TERM="xterm-256color")

    def commit(msg, day):
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"2025-03-{day:02d}T10:00:00"
        run(f"git add -A && git commit -q -m {msg!r}", repo, env)

    run("git init -q -b main && mkdir -p src tests", repo, env)
    open(os.path.join(repo, "src", "inventory.py"), "w").write(
        "DEFAULT_REORDER = 5\n\ndef needs_reorder(qty):\n    return qty < DEFAULT_REORDER\n")
    open(os.path.join(repo, "README.md"), "w").write("# shop\n")
    commit("Add inventory module", 3)
    open(os.path.join(repo, "tests", "test_inventory.py"), "w").write("def test_low():\n    pass\n")
    commit("Add inventory tests", 4)
    run("git tag v0.1.0 && git checkout -q -b reorder", repo, env)
    open(os.path.join(repo, "src", "orders.py"), "w").write("ORDERS = []\n")
    commit("Track open orders", 5)
    open(os.path.join(repo, "src", "inventory.py"), "w").write(
        "DEFAULT_REORDER = 10\n\ndef needs_reorder(qty, limit=None):\n"
        "    return qty < (limit or DEFAULT_REORDER)\n")
    open(os.path.join(repo, "build.sh"), "w").write("#!/bin/sh\n")
    os.chmod(os.path.join(repo, "build.sh"), 0o755)

    prompt = "\x1b[36m~/shop\x1b[0m on \x1b[35mreorder\x1b[0m \x1b[32m❯\x1b[0m "
    steps = [("git log --oneline --graph --decorate",
              "git log --oneline --graph --decorate --all --color=always"),
             ("git diff", "git diff --color=always src/inventory.py")]
    if not short:
        steps.insert(0, ("ls -l", "ls -lG | tail -n +2 | awk '{print $1, $NF}'"))
    text = ""
    for shown, real in steps:
        text += prompt + "\x1b[1m" + shown + "\x1b[0m\n" + run(real, repo, env)
    if not short:
        text += prompt + "\x1b[1mfor i in {0..15}; do printf ...; done\x1b[0m\n"
        text += "".join(f"\x1b[{40 + i}m    \x1b[0m " for i in range(8)) + "\n"
        text += "".join(f"\x1b[{100 + i}m    \x1b[0m " for i in range(8)) + "\n"
        text += prompt
    else:
        text = text.rstrip("\n").split("\n")
        text = "\n".join(text[:7])
    subprocess.run(["rm", "-rf", repo])
    return ansi_to_html(text, pal, None)


def ghostty_scene(variant):
    pal, ui = ghostty_palette(os.path.join(ROOT, "ghostty", terminals.ghostty_file(variant)))
    body_html = ansi_session(pal)
    cursor = (f'<span style="background:{ui["cursor-color"]};color:{ui["cursor-text"]}"> </span>')
    body = (f'<div class="win" style="color:{ui["foreground"]}">'
            f'<div class="title" style="background:{ui["background"]};color:{pal[8]}">'
            f'{lights()}<div class="ttl">~/shop — zsh</div></div>'
            f'<div style="flex:1;padding:10px 18px;font-size:15px;line-height:23px">'
            f'<pre>{body_html}{cursor}</pre></div></div>')
    return page(body, ui["background"])


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    for v in variants.VARIANTS:
        theme_path = os.path.join(ROOT, "vscode", "themes", vscode_gen.file_name(v))
        theme = json.load(open(theme_path))
        stem = os.path.join(ROOT, "assets", f"screenshot-{v['id']}")
        capture(emacs_scene(v), f"{stem}-emacs.png")
        capture(vscode_scene(v, theme_path, theme), f"{stem}-vscode.png")
        capture(ghostty_scene(v), f"{stem}-ghostty.png")


if __name__ == "__main__":
    main()
