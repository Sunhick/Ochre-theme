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


def _linear(c8):
    c = c8 / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _oklab_of_rgb8(rgb8):
    r, g, b = (_linear(c) for c in rgb8)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def oklch(L, C, h):
    """Return #RRGGBB for an OKLCH color, lowering chroma to fit in sRGB.

    Lightness and hue are kept exact, so a clipped color keeps its place in
    the ramp and its identity; it only gets a little less saturated.  The
    result is the 8-bit color perceptually nearest the target, not plain
    per-channel rounding, so low-chroma neutrals keep their intended hue.
    """
    rad = math.radians(h)
    while True:
        rgb = _oklab_to_linear_srgb(L, C * math.cos(rad), C * math.sin(rad))
        if _in_gamut(rgb) or C <= 0:
            break
        C -= 0.002
    target = (L, C * math.cos(rad), C * math.sin(rad))
    exact = [_encode(c) * 255 for c in rgb]
    candidates = [[min(max(math.floor(x) + d, 0), 255) for x, d in zip(exact, ds)]
                  for ds in ((i >> 2 & 1, i >> 1 & 1, i & 1) for i in range(8))]
    best = min(candidates, key=lambda c8: math.dist(_oklab_of_rgb8(c8), target))
    return "#" + "".join(f"{c:02X}" for c in best)


def luminance(hex_):
    rgb = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    """WCAG 2 contrast ratio between two #RRGGBB colors."""
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


# --- Perceptual distance and color-vision deficiency -------------------------

def oklab(hex_):
    """OKLab coordinates of a #RRGGBB color."""
    return _oklab_of_rgb8([int(hex_[i:i + 2], 16) for i in (1, 3, 5)])


def oklch_of(hex_):
    L, a, b = oklab(hex_)
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def delta_e(a, b):
    """OKLab distance; about 0.02 is a just-noticeable difference."""
    return math.dist(oklab(a), oklab(b))


# Machado, Oliveira and Fernandes (2009), full severity, on linear sRGB.
CVD = {
    "protanopia": ((0.152286, 1.052583, -0.204868),
                   (0.114503, 0.786281, 0.099216),
                   (-0.003882, -0.048116, 1.051998)),
    "deuteranopia": ((0.367322, 0.860646, -0.227968),
                     (0.280085, 0.672501, 0.047413),
                     (-0.011820, 0.042940, 0.968881)),
    "tritanopia": ((1.255528, -0.076749, -0.178779),
                   (-0.078411, 0.930809, 0.147602),
                   (0.004733, 0.691367, 0.303900)),
}


def simulate(hex_, kind):
    """OKLab coordinates of a color as seen with a color-vision deficiency."""
    lin = [_linear(int(hex_[i:i + 2], 16)) for i in (1, 3, 5)]
    m = CVD[kind]
    sim = [min(max(sum(m[r][c] * lin[c] for c in range(3)), 0.0), 1.0) for r in range(3)]
    l = (0.4122214708 * sim[0] + 0.5363325363 * sim[1] + 0.0514459929 * sim[2]) ** (1 / 3)
    mm = (0.2119034982 * sim[0] + 0.6806995451 * sim[1] + 0.1073969566 * sim[2]) ** (1 / 3)
    s = (0.0883024619 * sim[0] + 0.2817188376 * sim[1] + 0.6299787005 * sim[2]) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * mm - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * mm + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * mm - 0.8086757660 * s)
