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
    "syntax_text": {"property-text": "#CFCAC0"},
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

# Ochre Light: the same hues, deepened, on warm paper, for daytime.
OCHRE_LIGHT = {
    "id": "ochre-light",
    "theme": "ochre-light",
    "label": "Ochre Light",
    "kind": "light",
    "description": "Ochre by daylight: fired-clay accents on warm paper",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#E5E1D4",  # bg-deep
        "#F4F1E8",  # bg
        "#EBE7DB",  # bg-hl
        "#EBE7DB",  # bg-raised
        "#DCD6C5",  # region
        "#CFC9B8",  # border
        "#B3AD9C",  # guide
        "#8C8678",  # faint
        "#67635A",  # comment
        "#57534A",  # fg-dim
        "#35342E",  # fg
        "#1F1F1B",  # fg-bright
    ],
    "accents": {
        "rose":   "#AE414B",
        "clay":   "#904527",
        "copper": "#517142",
        "amber":  "#6F6040",
        "moss":   "#905E00",
        "sage":   "#2E6C60",
        "slate":  "#4F6888",
        "plum":   "#995177",
    },
    "accent_steps": {
        "tint":   (0.905, 0.35),
        "muted":  (0.850, 0.60),
        "soft":   (0.080, 0.95),
        "strong": (-0.090, 0.95),
    },
    "tint_offsets": {"rose": -0.015, "sage": 0.015},
    "syntax_text": {"property-text": "#4A4840"},
    "ui": {
        "ui-panel":     "#EEEADF",
        "ui-text":      "#4A4840",
        "ui-label":     "#5E5A51",
        "ui-muted":     "#69655C",
        "ui-disabled":  "#837E71",
        "ui-divider":   "#DAD5C7",
        "ui-guide":     "#DEDACD",
        "ui-hover":     "#E9E5D9",
        "ui-inactive":  "#E3DECF",
        "ui-button":    "#D8D2C2",
        "ui-accent":    "#7D5100",
        "ui-on-accent": "#FBF9F3",
        "ui-shadow":    "#B3AD9C",
    },
    "terminal": {
        "term-black": "#35342E",
        "term-bright-black": "#67635A",
        "term-white": "#7A7568",
        "term-bright-white": "#878173",
    },
    "terminal_ui": {
        "background": "#EEEADF",
        "cursor-text": "#FBF9F3",
        "selection-foreground": "#35342E",
    },
}

VARIANTS = [OCHRE, OCHRE_LIGHT]
