"""Palette swatch image (SVG, plus PNG when rsvg-convert is installed)."""

import shutil
import subprocess
import sys

from colorspace import contrast
from palette import ACCENTS, ACCENT_STEPS, NEUTRAL_ROLES, accent_key


def svg(variant, p):
    cell, gap, pad, row = 96, 12, 28, 40
    width = pad * 2 + len(NEUTRAL_ROLES) * cell + (len(NEUTRAL_ROLES) - 1) * gap
    out = []

    def text(x, y, s, fill, size=13, weight="normal"):
        out.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" '
                   f'font-weight="{weight}">{s}</text>')

    y = pad
    text(pad, y + 16, f"{variant['label']}: neutrals", p["fg-dim"], 15, "bold")
    y += 30
    for i, role in enumerate(NEUTRAL_ROLES):
        x = pad + i * (cell + gap)
        out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="56" rx="8" '
                   f'fill="{p[role]}" stroke="{p["border"]}"/>')
        text(x, y + 74, role, p["fg"], 12)
        text(x, y + 90, p[role], p["comment"], 11)
    y += 120
    text(pad, y + 16, "Accents", p["fg-dim"], 15, "bold")
    y += 30
    for j, step in enumerate(ACCENT_STEPS):
        text(pad + (j + 1) * (cell + gap), y + 12, step, p["comment"], 12)
    y += 22
    for name, *_ in ACCENTS:
        text(pad, y + 26, name, p[name], 13, "bold")
        for j, step in enumerate(ACCENT_STEPS):
            k = accent_key(name, step)
            x = pad + (j + 1) * (cell + gap)
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{row}" rx="6" '
                       f'fill="{p[k]}"/>')
            ink = max((p["bg-deep"], p["bg"], p["fg"], p["fg-bright"]),
                      key=lambda c: contrast(c, p[k]))
            text(x + 10, y + 25, p[k], ink, 11)
        y += row + 8
    height = y + pad - 8
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'font-family="Menlo, Consolas, monospace">'
            f'<rect width="100%" height="100%" rx="12" fill="{p["bg"]}"/>'
            + "".join(out) + "</svg>\n")


def write(variant, p, svg_path, png_path):
    with open(svg_path, "w") as f:
        f.write(svg(variant, p))
    if shutil.which("rsvg-convert"):
        subprocess.run(["rsvg-convert", "-z", "2", svg_path, "-o", png_path], check=True)
    else:
        print(f"rsvg-convert not found: {png_path} not updated", file=sys.stderr)


def file_stem(variant):
    return f"palette-{variant['id']}"
