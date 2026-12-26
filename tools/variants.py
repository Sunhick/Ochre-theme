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

# Ochre: fired-clay accents on a washed-out olive-gray, for the evening.
OCHRE = {
    "id": "ochre",
    "theme": "ochre",
    "label": "Ochre",
    "kind": "dark",
    "description": "Ochre and basalt, washed out: fired-clay accents on olive-gray",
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
        "rose":   "#E8747B",   # errors
        "clay":   "#E58D62",   # keywords, tags
        "copper": "#8FAF76",   # terminal green
        "amber":  "#CBC09B",   # types
        "moss":   "#E0AD67",   # functions, cursor, UI accent
        "sage":   "#80B5A2",   # strings
        "slate":  "#85A2C2",   # escapes, regex, links
        "plum":   "#D08BAB",   # constants, numbers
    },
    "accent_steps": {
        "tint":   (0.350, 0.40),
        "muted":  (0.400, 0.55),
        "soft":   (-0.120, 0.85),
        "strong": (0.085, 0.85),
    },
    # Diff lines differ in lightness as well as hue, for color blindness.
    "tint_offsets": {"rose": -0.015, "sage": 0.015},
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
        "ui-accent":    "#C99652",   # primary button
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

# Ochre Light: the same hues, deepened, on book paper, for daytime.
OCHRE_LIGHT = {
    "id": "ochre-light",
    "theme": "ochre-light",
    "label": "Ochre Light",
    "kind": "light",
    "description": "Ochre by daylight: fired-clay accents on book paper",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#E8DDC5",  # bg-deep
        "#F8EDD5",  # bg
        "#EEE3CB",  # bg-hl
        "#EEE3CB",  # bg-raised
        "#DDD2BA",  # region
        "#D0C5AE",  # border
        "#B5A99D",  # guide
        "#8E8377",  # faint
        "#6A6055",  # comment
        "#5A5045",  # fg-dim
        "#3A3026",  # fg
        "#241C12",  # fg-bright
    ],
    "accents": {
        "rose":   "#AE414B",
        "clay":   "#8A4024",
        "copper": "#4E6E3F",
        "amber":  "#6F6040",
        "moss":   "#8D5B00",
        "sage":   "#2E6C60",
        "slate":  "#4F6888",
        "plum":   "#964E74",
    },
    "accent_steps": {
        "tint":   (0.905, 0.35),
        "muted":  (0.850, 0.60),
        "soft":   (0.080, 0.95),
        "strong": (-0.090, 0.95),
    },
    "tint_offsets": {"rose": -0.015, "sage": 0.015},
    "syntax_text": {"comment-text": "#5F564B", "property-text": "#4E453A"},
    "ui": {
        "ui-panel":     "#F1E6CE",
        "ui-text":      "#4E453A",
        "ui-label":     "#61574C",
        "ui-muted":     "#6C6257",
        "ui-disabled":  "#857B6F",
        "ui-divider":   "#DCD1B9",
        "ui-guide":     "#E1D6BE",
        "ui-hover":     "#ECE1C9",
        "ui-inactive":  "#E5DAC2",
        "ui-button":    "#D9CEB6",
        "ui-accent":    "#7B4F00",
        "ui-on-accent": "#FFF5E0",
        "ui-shadow":    "#B5A99D",
    },
    "terminal": {
        "term-black": "#3A3026",
        "term-bright-black": "#6A6055",
        "term-white": "#7C7266",
        "term-bright-white": "#887E72",
    },
    "terminal_ui": {
        "background": "#F1E6CE",
        "cursor-text": "#FFF5E0",
        "selection-foreground": "#3A3026",
    },
}

VARIANTS = [OCHRE, OCHRE_LIGHT]
