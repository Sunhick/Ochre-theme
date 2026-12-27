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
  tint_chroma   optional {name: chroma} for the tint of one accent
  syntax_text   optional {role: spec} for the roles in palette.SYNTAX_TEXT
  ui            extra workbench grays used by tools/sources/ochre.json
  vscode_source VS Code theme template, written against role names
  vscode_colors optional {VS Code color: role} overrides for the template
  terminal      optional {term-* role: color} for black and white, which
                have no accent to follow
  terminal_ui   optional exact terminal background/foreground/cursor colors
  limits        optional overrides for LIMITS in tools/check.py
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
        "#101913",  # bg-deep: activity bar, status bar, title bar
        "#1A231D",  # bg: editor
        "#222A24",  # bg-hl: current line
        "#222A24",  # bg-raised: widgets, popups
        "#313A34",  # region: selection
        "#353E38",  # border
        "#454F48",  # guide: active indent guide
        "#988C74",  # faint: line numbers
        "#A6997F",  # comment
        "#B7A98C",  # fg-dim: operators
        "#D4C3A2",  # fg
        "#E4D3B2",  # fg-bright
    ],
    "accents": {
        "ochre":     "#EAB358",
        "verdigris": "#74BEAD",
        "lichen":    "#AAC688",
        "woad":      "#90A3B3",
        "madder":    "#D58CA6",
        "sienna":    "#DE984E",
        "cinnabar":  "#F3847A",
    },
    "accent_steps": {
        "tint":   (0.350, 0.40),
        "muted":  (0.400, 0.55),
        "soft":   (-0.082, 0.85),
        "strong": (0.085, 0.85),
    },
    # Diff lines differ in lightness as well as hue, for color blindness.
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018, "woad": -0.012, "madder": -0.006},
    "syntax_text": {"comment-text": "#ADA084", "doc-text": "#BFB194", "property-text": "#C7B899"},
    "ui": {
        "ui-panel":     "#151E18",   # sidebar, panel, terminal
        "ui-text":      "#C7B899",   # sidebar and widget text
        "ui-label":     "#AC9F84",   # section titles, status bar
        "ui-muted":     "#9F937A",   # inactive icons, placeholders
        "ui-disabled":  "#897E68",   # disabled and git-ignored items
        "ui-control":   "#727B71",   # input borders, scrollbar
        "ui-divider":   "#202923",
        "ui-guide":     "#27302A",
        "ui-hover":     "#1E2721",
        "ui-inactive":  "#212923",   # selection in an unfocused list
        "ui-button":    "#2A332D",   # secondary button
        "ui-accent":    "#D6A34C",   # primary button
        "ui-on-accent": "#101913",   # text on an accent
        "ui-shadow":    "#030804",
    },
    "terminal": {
        "term-black": "#475049",
        "term-bright-black": "#9F937A",
        "term-white": "#C7B899",
        "term-bright-white": "#E4D3B2",
    },
    "terminal_ui": {
        "background": "#151E18",
        "cursor-text": "#101913",
        "selection-foreground": "#D4C3A2",
    },
}

# Ochre Dim: Ochre with every text color turned down by the same factor, for
# very dark rooms.  The slate is the same.
OCHRE_DIM = {
    "id": "ochre-dim",
    "theme": "ochre-dim",
    "label": "Ochre Dim",
    "kind": "dark",
    "description": "Ochre with softer text, for very dark rooms",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#101913",  # bg-deep: activity bar, status bar, title bar
        "#1A231D",  # bg: editor
        "#222A24",  # bg-hl: current line
        "#222A24",  # bg-raised: widgets, popups
        "#2E3630",  # region: selection
        "#353E38",  # border
        "#454F48",  # guide: active indent guide
        "#938870",  # faint: line numbers
        "#9C9076",  # comment
        "#A79A7D",  # fg-dim: operators
        "#C2B291",  # fg
        "#D1C1A0",  # fg-bright
    ],
    "accents": {
        "ochre":     "#D8A246",
        "verdigris": "#63AE9D",
        "lichen":    "#99B578",
        "woad":      "#8295A5",
        "madder":    "#C57E98",
        "sienna":    "#C58839",
        "cinnabar":  "#E2746B",
    },
    "accent_steps": {
        "tint":   (0.325, 0.40),
        "muted":  (0.375, 0.55),
        "soft":   (-0.036, 0.85),
        "strong": (0.085, 0.85),
    },
    # Diff lines differ in lightness as well as hue, for color blindness.
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018, "woad": -0.012, "madder": -0.006},
    "syntax_text": {"comment-text": "#9F9276", "doc-text": "#AFA184", "property-text": "#B6A889"},
    "ui": {
        "ui-panel":     "#151E18",   # sidebar, panel, terminal
        "ui-text":      "#B6A889",   # sidebar and widget text
        "ui-label":     "#9C9075",   # section titles, status bar
        "ui-muted":     "#958A71",   # inactive icons, placeholders
        "ui-disabled":  "#7D725C",   # disabled and git-ignored items
        "ui-control":   "#727B71",   # input borders, scrollbar
        "ui-divider":   "#202923",
        "ui-guide":     "#27302A",
        "ui-hover":     "#1E2721",
        "ui-inactive":  "#212923",   # selection in an unfocused list
        "ui-button":    "#2A332D",   # secondary button
        "ui-accent":    "#C5933B",   # primary button
        "ui-on-accent": "#101913",   # text on an accent
        "ui-shadow":    "#030804",
    },
    "terminal": {
        "term-black": "#475049",
        "term-bright-black": "#958A71",
        "term-white": "#B6A889",
        "term-bright-white": "#D1C1A0",
    },
    # Softer than Ochre's limits; see LIMITS in tools/check.py.
    "limits": {
        "fg": 7, "fg-dim": 5.5, "comment-text": 5, "accent": 5,
        "highlight": 4, "glare": {"fg": 8, "fg-bright": 9.5},
        "blue": (0.03, 0.34, 0.40),
    },
    "terminal_ui": {
        "background": "#151E18",
        "cursor-text": "#101913",
        "selection-foreground": "#C2B291",
    },
}

# Ochre Light: the same hues, deepened, on a raw ochre page, for daytime.
OCHRE_LIGHT = {
    "id": "ochre-light",
    "theme": "ochre-light",
    "label": "Ochre Light",
    "kind": "light",
    "description": "Mineral pigments on a raw ochre page, led by ochre",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#D7B989",  # bg-deep
        "#E6C99A",  # bg
        "#DFC191",  # bg-hl
        "#DDBF8F",  # bg-raised
        "#D8B178",  # region
        "#BFA272",  # border
        "#A6886D",  # guide
        "#625348",  # faint
        "#594A3F",  # comment
        "#4A3C31",  # fg-dim
        "#2F2218",  # fg
        "#1C1107",  # fg-bright
    ],
    "accents": {
        "ochre":     "#5D3900",
        "verdigris": "#03413D",
        "lichen":    "#334E2F",
        "woad":      "#274A6B",
        "madder":    "#762D52",
        "sienna":    "#5E2117",
        "cinnabar":  "#8D1928",
    },
    "accent_steps": {
        "tint":   (0.836, 0.45),
        "muted":  (0.781, 0.65),
        "soft":   (0.045, 0.95),
        "strong": (-0.090, 0.95),
    },
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018, "ochre": -0.018},
    "tint_chroma": {"ochre": 0.098},
    # The page leaves less room for contrast, so match fills are lighter.
    "vscode_colors": {
        "editor.findMatchBackground": "sienna/22",
        "editor.findMatchHighlightBackground": "sienna/1C",
        "peekViewResult.matchHighlightBackground": "sienna/22",
        "peekViewEditor.matchHighlightBackground": "sienna/22",
    },
    "syntax_text": {"comment-text": "#55463B", "doc-text": "#44372C", "property-text": "#3E3025"},
    "ui": {
        "ui-panel":     "#E0C292",
        "ui-text":      "#3E3025",
        "ui-label":     "#514439",
        "ui-muted":     "#56473C",
        "ui-disabled":  "#726256",
        "ui-control":   "#746451",   # input borders, scrollbar
        "ui-divider":   "#CBAD7D",
        "ui-guide":     "#D1B383",
        "ui-hover":     "#D7B887",
        "ui-inactive":  "#D4B686",
        "ui-button":    "#C8AB7B",
        "ui-accent":    "#4F3002",
        "ui-on-accent": "#F4E1C5",
        "ui-shadow":    "#A6886D",
    },
    "terminal": {
        "term-black": "#2F2218",
        "term-bright-black": "#5B4C41",
        "term-white": "#3E3025",
        "term-bright-white": "#1C1107",
    },
    "terminal_ui": {
        "background": "#E0C292",
        "cursor-text": "#F4E1C5",
        "selection-foreground": "#2F2218",
    },
}

VARIANTS = [OCHRE, OCHRE_DIM, OCHRE_LIGHT]
