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

# Ochre: mineral pigments on green slate, for the evening.
OCHRE = {
    "id": "ochre",
    "theme": "ochre",
    "label": "Ochre",
    "kind": "dark",
    "description": "Mineral pigments on green slate, led by ochre gold",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#141D17",  # bg-deep: activity bar, status bar, title bar
        "#1E2721",  # bg: editor
        "#252F29",  # bg-hl: current line
        "#252F29",  # bg-raised: widgets, popups
        "#303933",  # region: selection
        "#3A433D",  # border
        "#4A544D",  # guide: active indent guide
        "#958C79",  # faint: line numbers
        "#A29985",  # comment
        "#B3A992",  # fg-dim: operators
        "#E9DEC6",  # fg
        "#F7ECD4",  # fg-bright
    ],
    "accents": {
        "ochre":     "#EDB960",
        "verdigris": "#77C3B7",
        "lichen":    "#B8C88F",
        "woad":      "#8FA7BC",
        "madder":    "#D990AC",
        "sienna":    "#DCA077",
        "cinnabar":  "#F2857A",
    },
    "accent_steps": {
        "tint":   (0.350, 0.40),
        "muted":  (0.400, 0.55),
        "soft":   (-0.120, 0.85),
        "strong": (0.085, 0.85),
    },
    # Diff lines differ in lightness as well as hue, for color blindness.
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018},
    "syntax_text": {"comment-text": "#ADA490", "property-text": "#D2C8B1"},
    "ui": {
        "ui-panel":     "#19221C",   # sidebar, panel, terminal
        "ui-text":      "#D2C8B1",   # sidebar and widget text
        "ui-label":     "#A99F88",   # section titles, status bar
        "ui-muted":     "#9C937F",   # inactive icons, placeholders
        "ui-disabled":  "#867E6B",   # disabled and git-ignored items
        "ui-control":   "#727B71",   # input borders, scrollbar
        "ui-divider":   "#242D27",
        "ui-guide":     "#2C342E",
        "ui-hover":     "#222B25",
        "ui-inactive":  "#252E28",   # selection in an unfocused list
        "ui-button":    "#2F3731",   # secondary button
        "ui-accent":    "#D6A34C",   # primary button
        "ui-on-accent": "#141D17",   # text on an accent
        "ui-shadow":    "#050B06",
    },
    "terminal": {
        "term-black": "#4C554E",
        "term-bright-black": "#9C937F",
        "term-white": "#D2C8B1",
        "term-bright-white": "#F7ECD4",
    },
    "terminal_ui": {
        "background": "#19221C",
        "cursor-text": "#141D17",
        "selection-foreground": "#E9DEC6",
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
        "#E5D1B4",  # bg-deep
        "#F4E1C5",  # bg
        "#EBD7BA",  # bg-hl
        "#EBD7BA",  # bg-raised
        "#DAC6A9",  # region
        "#CDB99C",  # border
        "#B0A093",  # guide
        "#706156",  # faint
        "#66574C",  # comment
        "#56483D",  # fg-dim
        "#35281E",  # fg
        "#20150B",  # fg-bright
    ],
    "accents": {
        "ochre":     "#6F4900",
        "verdigris": "#0B524C",
        "lichen":    "#455C38",
        "woad":      "#38597C",
        "madder":    "#7A3054",
        "sienna":    "#693118",
        "cinnabar":  "#A02E33",
    },
    "accent_steps": {
        "tint":   (0.905, 0.35),
        "muted":  (0.850, 0.60),
        "soft":   (0.080, 0.95),
        "strong": (-0.090, 0.95),
    },
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018},
    "syntax_text": {"comment-text": "#5D4E43", "property-text": "#4B3D32"},
    "ui": {
        "ui-panel":     "#EEDABD",
        "ui-text":      "#4B3D32",
        "ui-label":     "#5D4F44",
        "ui-muted":     "#625348",
        "ui-disabled":  "#7E6E62",
        "ui-control":   "#82715E",   # input borders, scrollbar
        "ui-divider":   "#D9C5A8",
        "ui-guide":     "#DECAAD",
        "ui-hover":     "#E9D5B8",
        "ui-inactive":  "#E2CEB1",
        "ui-button":    "#D6C2A5",
        "ui-accent":    "#5E3D00",
        "ui-on-accent": "#FDE8CA",
        "ui-shadow":    "#B0A093",
    },
    "terminal": {
        "term-black": "#35281E",
        "term-bright-black": "#66574C",
        "term-white": "#6F6055",
        "term-bright-white": "#7B6C60",
    },
    "terminal_ui": {
        "background": "#EEDABD",
        "cursor-text": "#FDE8CA",
        "selection-foreground": "#35281E",
    },
}

VARIANTS = [OCHRE, OCHRE_LIGHT]
