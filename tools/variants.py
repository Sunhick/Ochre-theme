"""Loam variants.

Each variant gives OKLCH values; tools/palette.py supplies the roles and
accent hues.  Adding a light theme means adding one entry to VARIANTS with
an inverted ramp: light backgrounds, dark text, accents around L 0.50,
tints near L 0.95.

Fields:
  id            short id used in file names
  theme         Emacs theme symbol (emacs/<theme>-theme.el)
  label         display name (VS Code theme picker, README)
  kind          "dark" or "light" (VS Code uiTheme and theme type)
  neutrals      (L, C, hue) per role in palette.NEUTRAL_ROLES order
  accents       {name: (L, C)} or {name: (L, C, hue)} base syntax color per
                accent; a hue here overrides the shared one in palette.py
  accent_steps  tint/muted: (L, chroma factor), same L for every hue;
                soft/strong: (L offset from base, chroma factor)
  tint_offsets  optional {name: L offset} for tint/muted of one accent
"""

DARK = {
    "id": "dark",
    "theme": "loam",
    "label": "Loam",
    "kind": "dark",
    "description": "Soft twilight dark theme with warm matte colors",
    # Background steps are small and even (0.030) so surfaces layer
    # smoothly; text steps widen so each text level is clearly distinct.
    # Surfaces are a warm charcoal (hue 58) whose hue glides toward the
    # cream text (88), so surface, grays and text read as one warm family
    # and the green accents never sit on a green background.  Chroma grows
    # toward the text, so body text reads as cream rather than gray.
    "neutrals": [
        (0.245, 0.010, 55),   # bg-deep
        (0.277, 0.011, 58),   # bg
        (0.307, 0.012, 60),   # bg-hl
        (0.337, 0.013, 62),   # bg-raised
        (0.377, 0.015, 65),   # region
        (0.420, 0.016, 68),   # border
        (0.490, 0.018, 72),   # guide
        (0.585, 0.020, 76),   # faint
        (0.680, 0.024, 80),   # comment
        (0.785, 0.030, 84),   # fg-dim
        (0.880, 0.038, 88),   # fg
        (0.940, 0.032, 90),   # fg-bright
    ],
    # Matte: chroma is low and lightness held back, so the accents read as
    # flat paint rather than light.  Lightness is graded by hue, the way
    # natural pigments differ in value: amber and sage brightest, the reds
    # and moss deepest.  The grading also keeps the pairs that sit side by
    # side in code (keyword/function, function/string, function/type,
    # parameter/string) apart for red-green and blue-yellow color blindness,
    # where lightness is the cue that survives.  tools/check.py enforces it.
    "accents": {
        "rose":   (0.755, 0.115),
        "clay":   (0.785, 0.064),
        "copper": (0.785, 0.085),
        "amber":  (0.860, 0.088),
        "moss":   (0.765, 0.082),
        "sage":   (0.855, 0.064),
        "slate":  (0.770, 0.052),
        "plum":   (0.780, 0.064),
    },
    # Diff backgrounds: removed lines a little darker, added lines a little
    # lighter, so they differ in lightness as well as hue.  Every other
    # tint and muted step keeps the shared lightness.
    "tint_offsets": {"rose": -0.015, "sage": 0.020},
    "accent_steps": {
        "tint":   (0.340, 0.35),
        "muted":  (0.435, 0.60),
        "soft":   (-0.120, 0.85),
        "strong": (0.070, 0.85),
    },
}

# Earthenware: Loam's surfaces with the warmer, more saturated accents of a
# fired-clay palette: terracotta keywords, amber functions, teal strings,
# khaki types, rose constants, blue parameters and green builtins.  Every
# neutral (surfaces and text) is Loam's.  Accent lightness is raised to meet the same contrast
# and color-vision targets as Loam (tools/check.py).
EARTHENWARE = {
    "id": "earthenware",
    "theme": "earthenware",
    "label": "Earthenware",
    "kind": "dark",
    "description": "Fired-clay accents on Loam's warm charcoal",
    # Loam's full neutral ramp: surfaces, grays and text are identical.
    "neutrals": DARK["neutrals"],
    "accents": {
        "rose":   (0.742, 0.147, 27),    # errors
        "clay":   (0.794, 0.108, 31),    # keywords: terracotta
        "copper": (0.757, 0.079, 140),   # builtins, escapes: green
        "amber":  (0.810, 0.062, 92),    # types, cursor: khaki
        "moss":   (0.767, 0.109, 85),    # functions: amber
        "sage":   (0.816, 0.048, 173),   # strings: teal
        "slate":  (0.763, 0.059, 243),   # parameters, links: blue
        "plum":   (0.782, 0.090, 0),     # constants: rose
    },
    "accent_steps": DARK["accent_steps"],
    "tint_offsets": DARK["tint_offsets"],
}

VARIANTS = [DARK, EARTHENWARE]
