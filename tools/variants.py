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
  syntax_text   optional {"comment-text"|"doc-text": (L, C, hue)} to color
                comments apart from the neutral comment gray
"""

DARK = {
    "id": "dark",
    "theme": "loam",
    "label": "Loam",
    "kind": "dark",
    "description": "Soft twilight dark theme with warm matte colors",
    # A softened, slightly washed-out depth: the background sits at L 0.300
    # with very little chroma, so the window reads as a soft warm gray
    # rather than near-black, and overall contrast is gentle.  Background
    # steps are small and even (0.030) so surfaces layer smoothly; text steps
    # widen so each text level is clearly distinct.  Hue glides from warm
    # charcoal (58) to cream (88) and chroma grows toward the text, so body
    # text reads as cream rather than gray.
    "neutrals": [
        (0.270, 0.008, 55),   # bg-deep
        (0.300, 0.008, 58),   # bg
        (0.330, 0.012, 60),   # bg-hl
        (0.360, 0.010, 62),   # bg-raised
        (0.400, 0.011, 65),   # region
        (0.440, 0.012, 68),   # border
        (0.510, 0.015, 72),   # guide
        (0.615, 0.016, 76),   # faint
        (0.705, 0.020, 80),   # comment
        (0.795, 0.026, 84),   # fg-dim
        (0.890, 0.034, 88),   # fg
        (0.950, 0.030, 90),   # fg-bright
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
        "tint":   (0.350, 0.35),
        "muted":  (0.415, 0.60),
        "soft":   (-0.120, 0.85),
        "strong": (0.070, 0.85),
    },
}

# Earthenware: Loam's base with the hues of a fired-clay palette, made
# matte and graded by Loam's design language: terracotta keywords, amber functions, teal strings,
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
    # Matte, like Loam: chroma about a quarter lower than the fired-clay
    # source, errors keeping the most.  Lightness is graded the same way:
    # amber and sage lightest, moss and errors deepest.
    "accents": {
        "rose":   (0.742, 0.115, 27),    # errors
        "clay":   (0.800, 0.080, 31),    # keywords: terracotta
        "copper": (0.780, 0.064, 140),   # builtins, escapes: green
        "amber":  (0.850, 0.060, 92),    # types, cursor: khaki
        "moss":   (0.745, 0.082, 85),    # functions: amber
        "sage":   (0.850, 0.048, 173),   # strings: teal
        "slate":  (0.780, 0.050, 243),   # parameters, links: blue
        "plum":   (0.760, 0.068, 358),   # constants: rose
    },
    "accent_steps": DARK["accent_steps"],
    "tint_offsets": DARK["tint_offsets"],
    # Comments and doc comments in lichen moss (#96AB7C) instead of gray.
    "syntax_text": {
        "comment-text": (0.713, 0.070, 128),
        "doc-text":     (0.713, 0.070, 128),
    },
}

# Ochre: the "Ochre & Basalt" theme used exactly as given.  VS Code uses
# tools/sources/ochre.json verbatim; the colors below are its own hex values,
# so Emacs, Chrome and the terminals match it.  It is not tuned to the
# contrast, color-blindness or design-language targets (tools/check.py
# skips those for exact variants).
OCHRE = {
    "id": "ochre",
    "theme": "ochre",
    "label": "Ochre",
    "kind": "dark",
    "description": "Ochre and basalt: fired-clay accents on a dark olive-gray",
    "exact": True,
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#141412",  # bg-deep: activity bar, status bar, title bar
        "#1E1E1B",  # bg: editor
        "#262622",  # bg-hl: current line
        "#262622",  # bg-raised: widgets, popups
        "#30302B",  # region: selection
        "#3A3A34",  # border
        "#4A4A43",  # guide: active indent guide
        "#595750",  # faint: line numbers
        "#807C73",  # comment
        "#B0ABA0",  # fg-dim: operators
        "#E2E1D9",  # fg
        "#F0EFE9",  # fg-bright
    ],
    "accents": {
        "rose":   "#D9665B",   # errors
        "clay":   "#D17B58",   # keywords, tags
        "copper": "#87AD7E",   # builtins (terminal green)
        "amber":  "#C9BA8D",   # types
        "moss":   "#DFAC68",   # functions, cursor in the source
        "sage":   "#76A898",   # strings
        "slate":  "#7E9BB8",   # escapes, regex, links
        "plum":   "#C47E93",   # constants, numbers
    },
    "accent_steps": DARK["accent_steps"] | {"tint": (0.284, 0.35), "muted": (0.349, 0.60)},
    "terminal": [
        "#262622",
        "#D9665B",
        "#87AD7E",
        "#DFAC68",
        "#7E9BB8",
        "#C47E93",
        "#76A898",
        "#CFCAC0",
        "#69665E",
        "#E57E73",
        "#9EC295",
        "#ECC080",
        "#96B2CC",
        "#D696A9",
        "#8FBDB0",
        "#F0EFE9",
    ],
    "terminal_ui": {
        "background": "#191916",
        "foreground": "#E2E1D9",
        "cursor": "#DFAC68",
        "cursor-text": "#141412",
        "selection-foreground": "#E2E1D9",
    },
}

VARIANTS = [DARK, EARTHENWARE, OCHRE]
