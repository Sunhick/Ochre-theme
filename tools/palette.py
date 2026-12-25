"""Midnight palette, defined in OKLCH.

OKLCH is a perceptual color space: equal steps in L (lightness) look like
equal steps to the eye, and colors with the same L look equally bright
whatever their hue.  The palette uses that in two ways:

* Neutrals are a 12-step ramp on one green hue.  Background steps are small
  and even, so surfaces layer smoothly; text steps are wider, so each text
  level is clearly distinct.  Chroma fades as lightness rises, so text is
  near-neutral while backgrounds keep their green tint.
* Accents share one lightness and chroma and differ only in hue, so no
  syntax color shouts louder than another.  Each accent has a 5-step scale
  (tint, muted, dim, base, bright) on the same hue for backgrounds, borders
  and terminal colors.

Run tools/build.py after editing this file.
"""

import math

NEUTRAL_HUE = 165

# (name, L, C) from darkest to lightest.
NEUTRALS = [
    ("n0",  0.160, 0.018),  # bg-deep: sidebars, inactive mode line, code blocks
    ("n1",  0.190, 0.020),  # bg: editor background
    ("n2",  0.220, 0.021),  # bg-hl: current line, header line
    ("n3",  0.255, 0.022),  # bg-raised: mode line, popups
    ("n4",  0.300, 0.024),  # region: selection
    ("n5",  0.350, 0.024),  # border
    ("n6",  0.420, 0.022),  # guide: active indent guide, scrollbar
    ("n7",  0.520, 0.020),  # faint: line numbers
    ("n8",  0.630, 0.018),  # comment
    ("n9",  0.750, 0.015),  # fg-dim: docs, punctuation
    ("n10", 0.860, 0.012),  # fg: body text
    ("n11", 0.940, 0.008),  # fg-bright: emphasis, bright white
]

NEUTRAL_ROLES = {
    "bg-deep": "n0", "bg": "n1", "bg-hl": "n2", "bg-raised": "n3",
    "region": "n4", "border": "n5", "guide": "n6", "faint": "n7",
    "comment": "n8", "fg-dim": "n9", "fg": "n10", "fg-bright": "n11",
}

# Accent hues in degrees, ordered around the color wheel.
ACCENTS = [
    ("rose",    22, "errors, deletions"),
    ("ember",   45, "constants, numbers"),
    ("horizon", 75, "functions, cursor, headings"),
    ("lantern", 92, "warnings, escapes"),
    ("meadow", 140, "strings, additions"),
    ("lagoon", 190, "types, regex"),
    ("sky",    255, "variables, parameters, properties, links"),
    ("dusk",   295, "keywords, tags, prompts"),
    ("heather", 340, "builtins, preprocessor, decorators"),
]

# (step, L, C): one tonal scale applied to every accent hue.
ACCENT_STEPS = [
    ("tint",   0.265, 0.040),  # diff line background, search lazy match
    ("muted",  0.370, 0.075),  # refined diff, strong highlight
    ("dim",    0.680, 0.125),  # secondary accent, hover
    ("base",   0.820, 0.135),  # syntax color
    ("bright", 0.905, 0.075),  # terminal bright colors, active emphasis
]


# --- OKLCH -> sRGB ---------------------------------------------------------

def _oklab_to_linear(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (
        +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


def _in_gamut(rgb):
    return all(-1e-4 <= c <= 1 + 1e-4 for c in rgb)


def _encode(c):
    c = min(max(c, 0.0), 1.0)
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def oklch(L, C, h):
    """Return #RRGGBB, lowering chroma until the color fits in sRGB."""
    rad = math.radians(h)
    while True:
        rgb = _oklab_to_linear(L, C * math.cos(rad), C * math.sin(rad))
        if _in_gamut(rgb) or C <= 0:
            break
        C -= 0.002
    return "#" + "".join(f"{round(_encode(c) * 255):02X}" for c in rgb)


def luminance(hex_):
    rgb = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


# --- Resolved palette ------------------------------------------------------

def build():
    """Return {name: hex} for every neutral step, role and accent step."""
    p = {}
    for name, L, C in NEUTRALS:
        p[name] = oklch(L, C, NEUTRAL_HUE)
    for role, step in NEUTRAL_ROLES.items():
        p[role] = p[step]
    for name, hue, _ in ACCENTS:
        for step, L, C in ACCENT_STEPS:
            hexv = oklch(L, C, hue)
            p[name if step == "base" else f"{name}-{step}"] = hexv
    return p


if __name__ == "__main__":
    p = build()
    bg = p["bg"]
    for name, *_ in NEUTRALS:
        print(f"{name:4} {p[name]}  {contrast(p[name], bg):5.2f}:1")
    for name, *_ in ACCENTS:
        steps = "  ".join(p[name if s == 'base' else f'{name}-{s}'] for s, *_ in ACCENT_STEPS)
        print(f"{name:8} {steps}  base {contrast(p[name], bg):5.2f}:1")
