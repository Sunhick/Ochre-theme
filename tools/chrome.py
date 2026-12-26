"""Chrome browser theme (an unpacked theme extension).

Writes chrome/<label>/manifest.json, plus an icon when rsvg-convert is
installed.  Surfaces follow the editors: the window frame and tab strip are
bg-deep (window chrome), the active tab and toolbar are bg (the editor
surface), and the address bar is bg-hl (an input).
"""

import json
import shutil
import subprocess

# Chrome theme color key -> palette role.
COLORS = {
    "frame": "bg-deep",
    "frame_inactive": "bg-deep",
    "frame_incognito": "bg-deep",
    "frame_incognito_inactive": "bg-deep",
    "background_tab": "bg-deep",
    "background_tab_inactive": "bg-deep",
    "toolbar": "bg",
    "tab_text": "fg",
    "tab_background_text": "comment",
    "tab_background_text_inactive": "ui-muted",
    "tab_background_text_incognito": "comment",
    "bookmark_text": "fg-dim",
    "toolbar_text": "fg",
    "toolbar_button_icon": "fg-dim",
    "omnibox_background": "bg-hl",
    "omnibox_text": "fg",
    "ntp_background": "bg",
    "ntp_text": "fg",
    "ntp_link": "woad",
    "ntp_header": "bg-raised",
}

# (text key, background key, minimum contrast) checked by tools/check.py.
CONTRAST = [
    ("tab_text", "toolbar", 9),
    ("toolbar_text", "toolbar", 9),
    ("omnibox_text", "omnibox_background", 8),
    ("tab_background_text", "frame", 4.5),
    ("bookmark_text", "toolbar", 6),
    ("ntp_text", "ntp_background", 9),
    ("ntp_link", "ntp_background", 4.5),
]


def rgb(hex_):
    return [int(hex_[i:i + 2], 16) for i in (1, 3, 5)]


def manifest(variant, p, version, with_icon):
    m = {
        "manifest_version": 3,
        "name": variant["label"],
        "version": version,
        "description": variant["description"] + ".",
        "theme": {"colors": {key: rgb(p[role]) for key, role in COLORS.items()}},
    }
    if with_icon:
        m["icons"] = {"128": "icon.png"}
    return json.dumps(m, indent=2) + "\n"


def icon_svg(p):
    """A 128px icon: the background with three accent stripes."""
    stripes = "".join(
        f'<rect x="28" y="{36 + i * 22}" width="72" height="12" rx="6" fill="{p[c]}"/>'
        for i, c in enumerate(["ochre", "verdigris", "madder"]))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128">'
            f'<rect width="128" height="128" rx="28" fill="{p["bg"]}"/>{stripes}</svg>')


def write_icon(p, png_path):
    """Render icon.png; return False when rsvg-convert is missing."""
    if not shutil.which("rsvg-convert"):
        return False
    subprocess.run(["rsvg-convert", "-o", png_path], input=icon_svg(p).encode(), check=True)
    return True


def folder(variant):
    return variant["label"]
