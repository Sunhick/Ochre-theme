#!/usr/bin/env python3
"""Generate every Ochre artifact for every variant in tools/variants.py.

  emacs/<theme>-theme.el                     palette + call into ochre-theme-common.el
  vscode/themes/<theme>-<id>-color-theme.json
  vscode/package.json                        "contributes.themes" list
  ghostty/<label>                            Ghostty theme
  iterm/<label>.itermcolors                  iTerm2 color preset
  vscode/icon.png                            Marketplace icon (needs rsvg-convert)
  chrome/<label>/manifest.json, icon.png      Chrome theme extension
  chrome/Ochre Pages/                        manifest.json, palette.js, icon.png
  assets/palette-<id>.svg / .png             swatches (PNG needs rsvg-convert)
  README.md, vscode/README.md                palette tables between markers

Usage: python3 tools/build.py
"""

import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import chrome  # noqa: E402
import docs  # noqa: E402
import emacs  # noqa: E402
import pages  # noqa: E402
import palette  # noqa: E402
import swatches  # noqa: E402
import terminals  # noqa: E402
import variants  # noqa: E402
import vscode  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/"


def path(*parts):
    return os.path.join(ROOT, *parts)


def write(rel, text):
    os.makedirs(os.path.dirname(path(rel)), exist_ok=True)
    with open(path(rel), "w") as f:
        f.write(text)


def main():
    root_docs, vscode_docs, contributes = [], [], []
    version = json.load(open(path("vscode", "package.json")))["version"]
    for v in variants.VARIANTS:
        p = palette.build(v)

        write(os.path.join("emacs", emacs.file_name(v)), emacs.render(v, p, version))

        if v.get("vscode_source"):
            theme = vscode.from_template(v, p, json.load(open(path(v["vscode_source"]))))
        else:
            theme = vscode.theme(v, p)
        rel = os.path.join("themes", vscode.file_name(v))
        write(os.path.join("vscode", rel), json.dumps(theme, indent=2) + "\n")
        contributes.append({"label": v["label"],
                            "uiTheme": "vs-dark" if v["kind"] == "dark" else "vs",
                            "path": "./" + rel})

        write(os.path.join("ghostty", terminals.ghostty_file(v)), terminals.ghostty(v, p))
        os.makedirs(path("iterm"), exist_ok=True)
        with open(path("iterm", terminals.iterm_file(v)), "wb") as f:
            f.write(terminals.iterm(v, p))

        cdir = path("chrome", chrome.folder(v))
        os.makedirs(cdir, exist_ok=True)
        has_icon = chrome.write_icon(p, os.path.join(cdir, "icon.png"))
        write(os.path.join("chrome", chrome.folder(v), "manifest.json"),
              chrome.manifest(v, p, version, has_icon))

        stem = swatches.file_stem(v)
        os.makedirs(path("assets"), exist_ok=True)
        swatches.write(v, p, path("assets", stem + ".svg"), path("assets", stem + ".png"))

        root_docs.append(docs.section(v, p, f"assets/{stem}.png"))
        vscode_docs.append(docs.section(v, p, f"{RAW}assets/{stem}.png"))

        source = " (from " + v["vscode_source"] + ")" if v.get("vscode_source") else ""
        print(f"{v['label']}{source}: {len(theme['colors'])} workbench colors, "
              f"{len(theme['tokenColors'])} token rules, "
              f"{len(theme['semanticTokenColors'])} semantic rules")

    p = palette.build(variants.OCHRE)
    chrome.write_icon(p, path("vscode", "icon.png"))
    has_icon = chrome.write_icon(p, path("chrome", pages.FOLDER, "icon.png"))
    write(os.path.join("chrome", pages.FOLDER, "manifest.json"), pages.manifest(version, has_icon))
    write(os.path.join("chrome", pages.FOLDER, "palette.js"), pages.palette_js(p))

    pkg_path = path("vscode", "package.json")
    pkg = json.load(open(pkg_path))
    pkg["contributes"]["themes"] = contributes
    write(pkg_path, json.dumps(pkg, indent=2) + "\n")

    for rel, sections in (("README.md", root_docs), ("vscode/README.md", vscode_docs)):
        text = open(path(rel)).read()
        write(rel, docs.replace_block(text, "".join(sections)))


if __name__ == "__main__":
    main()
