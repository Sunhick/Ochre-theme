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
  accents       {name: (L, C)} base syntax color per accent
  accent_steps  tint/muted: (L, chroma factor), same L for every hue;
                soft/strong: (L offset from base, chroma factor)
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
    # Lightness is graded by hue, the way natural pigments differ in value:
    # yellow brightest, red deepest.  Chroma is low and lightness slightly held back, so the
    # accents read as matte paint rather than light: flat, calm and free of
    # glow at night.  Errors keep the most chroma so they stay urgent.
    "accents": {
        "rose":   (0.755, 0.115),
        "clay":   (0.790, 0.064),
        "copper": (0.785, 0.085),
        "amber":  (0.830, 0.088),
        "moss":   (0.805, 0.082),
        "sage":   (0.790, 0.064),
        "slate":  (0.785, 0.052),
        "plum":   (0.780, 0.064),
    },
    "accent_steps": {
        "tint":   (0.340, 0.35),
        "muted":  (0.435, 0.60),
        "soft":   (-0.120, 0.85),
        "strong": (0.070, 0.85),
    },
}

VARIANTS = [DARK]
