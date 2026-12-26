"""OKLCH to sRGB conversion and WCAG contrast.

OKLCH is a perceptual color space: equal steps in L (lightness) look like
equal steps, and colors with the same L look equally bright whatever their
hue.  That is what lets the palette keep every accent at the same visual
weight.
"""

import math


def _oklab_to_linear_srgb(L, a, b):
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
    """Return #RRGGBB for an OKLCH color, lowering chroma to fit in sRGB.

    Lightness and hue are kept exact, so a clipped color keeps its place in
    the ramp and its identity; it only gets a little less saturated.
    """
    rad = math.radians(h)
    while True:
        rgb = _oklab_to_linear_srgb(L, C * math.cos(rad), C * math.sin(rad))
        if _in_gamut(rgb) or C <= 0:
            break
        C -= 0.002
    return "#" + "".join(f"{round(_encode(c) * 255):02X}" for c in rgb)


def luminance(hex_):
    rgb = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    """WCAG 2 contrast ratio between two #RRGGBB colors."""
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)
