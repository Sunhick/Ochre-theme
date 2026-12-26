"""Ochre variants.

Each variant gives exact "#RRGGBB" colors (or OKLCH values);
tools/palette.py supplies the roles.  Every port, VS Code included, reads
these colors, so this is the only place to change one.

Fields:
  id            short id used in file names
  theme         Emacs theme symbol (emacs/<theme>-theme.el)
  label         display name (VS Code theme picker, README)
  kind          "dark" or "light" (VS Code uiTheme and theme type)
  neutrals      (L, C, hue) or "#RRGGBB" per role in palette.NEUTRAL_ROLES order
  accents       {name: (L, C, hue)} or {name: "#RRGGBB"} base syntax colors
  accent_steps  tint/muted: (L, chroma factor), same L for every hue;
                soft/strong: (L offset from base, chroma factor)
  tint_offsets  optional {name: L offset} for tint/muted of one accent
  syntax_text   optional {role: spec} for the roles in palette.SYNTAX_TEXT
  ui            extra workbench grays used by tools/sources/ochre.json
  vscode_source VS Code theme template, written against role names
  terminal      optional {term-* role: color} for black and white, which
                have no accent to follow
  terminal_ui   optional exact terminal background/foreground/cursor colors
"""

# Ochre: mineral pigments on olive-gray stone, for the evening.
OCHRE = {
    "id": "ochre",
    "theme": "ochre",
    "label": "Ochre",
    "kind": "dark",
    "description": "Mineral pigments on dark stone, led by ochre gold",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#1E1F1D",  # bg-deep: activity bar, status bar, title bar
        "#292926",  # bg: editor
        "#32312D",  # bg-hl: current line
        "#32312D",  # bg-raised: widgets, popups
        "#3C3C37",  # region: selection
        "#464640",  # border
        "#565750",  # guide: active indent guide
        "#74726B",  # faint: line numbers
        "#938F86",  # comment
        "#B0ABA0",  # fg-dim: operators
        "#E2E1D9",  # fg
        "#F0EFE9",  # fg-bright
    ],
    "accents": {
        "ochre":     "#EEBA61",
        "verdigris": "#71C3BE",
        "lichen":    "#B7C792",
        "woad":      "#8BAAD3",
        "madder":    "#CF85AA",
        "sienna":    "#DA9F79",
        "cinnabar":  "#EC7364",
    },
    "accent_steps": {
        "tint":   (0.350, 0.40),
        "muted":  (0.400, 0.55),
        "soft":   (-0.120, 0.85),
        "strong": (0.085, 0.85),
    },
    # Diff lines differ in lightness as well as hue, for color blindness.
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018},
    "syntax_text": {"comment-text": "#A8A398", "property-text": "#CFCAC0"},
    "ui": {
        "ui-panel":     "#242421",   # sidebar, panel, terminal
        "ui-text":      "#CFCAC0",   # sidebar and widget text
        "ui-label":     "#A6A197",   # section titles, status bar
        "ui-muted":     "#8D8A81",   # inactive icons, placeholders
        "ui-disabled":  "#7F7C73",   # disabled and git-ignored items
        "ui-divider":   "#2F2F2B",
        "ui-guide":     "#363733",
        "ui-hover":     "#2D2D29",
        "ui-inactive":  "#30302C",   # selection in an unfocused list
        "ui-button":    "#3A3A35",   # secondary button
        "ui-accent":    "#D6A34C",   # primary button
        "ui-on-accent": "#1E1F1D",   # text on an accent
        "ui-shadow":    "#0D0D0B",
    },
    "terminal": {
        "term-black": "#5A5851",
        "term-bright-black": "#8D8A81",
        "term-white": "#CFCAC0",
        "term-bright-white": "#F0EFE9",
    },
    "terminal_ui": {
        "background": "#242421",
        "cursor-text": "#1E1F1D",
        "selection-foreground": "#E2E1D9",
    },
}

# Ochre Light: the same hues, deepened, on a buff page, for daytime.
OCHRE_LIGHT = {
    "id": "ochre-light",
    "theme": "ochre-light",
    "label": "Ochre Light",
    "kind": "light",
    "description": "Mineral pigments on a buff page, led by ochre",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#E4D6C7",  # bg-deep
        "#F4E6D7",  # bg
        "#EADCCD",  # bg-hl
        "#EADCCD",  # bg-raised
        "#D9CBBC",  # region
        "#CCBEAF",  # border
        "#B3A49B",  # guide
        "#8D7E75",  # faint
        "#695B53",  # comment
        "#584C44",  # fg-dim
        "#382C24",  # fg
        "#231811",  # fg-bright
    ],
    "accents": {
        "ochre":     "#7E5300",
        "verdigris": "#0F6E71",
        "lichen":    "#4D663C",
        "woad":      "#395786",
        "madder":    "#833354",
        "sienna":    "#753C22",
        "cinnabar":  "#B3353A",
    },
    "accent_steps": {
        "tint":   (0.905, 0.35),
        "muted":  (0.850, 0.60),
        "soft":   (0.080, 0.95),
        "strong": (-0.090, 0.95),
    },
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018},
    "syntax_text": {"comment-text": "#5E5149", "property-text": "#4D4139"},
    "ui": {
        "ui-panel":     "#EDDFD0",
        "ui-text":      "#4D4139",
        "ui-label":     "#60534A",
        "ui-muted":     "#6B5D54",
        "ui-disabled":  "#84766D",
        "ui-divider":   "#D8CABB",
        "ui-guide":     "#DDCFC0",
        "ui-hover":     "#E8DACB",
        "ui-inactive":  "#E1D3C4",
        "ui-button":    "#D5C7B8",
        "ui-accent":    "#6B4500",
        "ui-on-accent": "#FDEDDE",
        "ui-shadow":    "#B3A49B",
    },
    "terminal": {
        "term-black": "#382C24",
        "term-bright-black": "#695B53",
        "term-white": "#7B6D64",
        "term-bright-white": "#877970",
    },
    "terminal_ui": {
        "background": "#EDDFD0",
        "cursor-text": "#FDEDDE",
        "selection-foreground": "#382C24",
    },
}

VARIANTS = [OCHRE, OCHRE_LIGHT]
