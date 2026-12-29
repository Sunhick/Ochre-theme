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
  fill_page     optional share (0 to 1) of the page color mixed into every
                tint and muted fill; lightness is unchanged
  fill_chroma   optional {name: (tint, muted)} chroma for one accent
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
        "#27302A",  # bg-raised: widgets, popups (a step above the current line)
        "#313A34",  # region: selection
        "#3A433D",  # border (clear of the selection)
        "#454F48",  # guide: active indent guide
        "#988C74",  # faint: line numbers
        "#A6997F",  # comment
        "#B7A98C",  # fg-dim: operators
        "#DBC193",  # fg
        "#EBD1A3",  # fg-bright
    ],
    "accents": {
        "ochre":     "#F0B24D",
        "verdigris": "#7ABBAE",
        "lichen":    "#B5C978",
        "woad":      "#90A3B3",
        "madder":    "#D28F9D",
        "sienna":    "#D99937",
        "cinnabar":  "#ED836A",
    },
    "accent_steps": {
        "tint":   (0.350, 0.40),
        "muted":  (0.400, 0.55),
        "soft":   (-0.080, 0.85),
        "strong": (0.085, 0.85),
    },
    # Diff lines differ in lightness as well as hue, for color blindness.
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018, "woad": -0.012, "madder": -0.006},
    "syntax_text": {"comment-text": "#ADA084", "doc-text": "#C3B08E", "property-text": "#CEB68B"},
    "ui": {
        "ui-panel":     "#151E18",   # sidebar, panel, terminal
        "ui-text":      "#CEB68B",   # sidebar and widget text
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
        "term-white": "#CEB68B",
        "term-bright-white": "#EBD1A3",
    },
    "terminal_ui": {
        "background": "#151E18",
        "cursor-text": "#101913",
        "selection-foreground": "#DBC193",
    },
}

# Ochre Dim: Ochre in lower light, for very dark rooms.  The slate keeps its
# hue but is deeper, and each pigment keeps its hue but is darker and a little
# less saturated.
OCHRE_DIM = {
    "id": "ochre-dim",
    "theme": "ochre-dim",
    "label": "Ochre Dim",
    "kind": "dark",
    "description": "Mineral pigments on a deeper green slate, for very dark rooms",
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#09110B",  # bg-deep: activity bar, status bar, title bar
        "#111A14",  # bg: editor
        "#19211B",  # bg-hl: current line
        "#1D241E",  # bg-raised: widgets, popups (a step above the current line)
        "#252C26",  # region: selection
        "#2C342E",  # border
        "#3B453E",  # guide: active indent guide
        "#858171",  # faint: line numbers (grayer, to stand apart from comments)
        "#92876F",  # comment
        "#A19579",  # fg-dim: operators
        "#BBA883",  # fg
        "#CAB792",  # fg-bright
    ],
    "accents": {
        "ochre":     "#D0983C",
        "verdigris": "#61A59A",
        "lichen":    "#96AD66",
        "woad":      "#758C9D",
        "madder":    "#BA7F94",
        "sienna":    "#BE7D22",
        "cinnabar":  "#D5715C",
    },
    "accent_steps": {
        "tint":   (0.290, 0.42),
        "muted":  (0.342, 0.58),
        "soft":   (-0.028, 0.85),
        "strong": (0.085, 0.85),
    },
    # Diff lines differ in lightness as well as hue, for color blindness.
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018, "woad": -0.012, "madder": -0.006},
    "syntax_text": {"comment-text": "#95896F", "doc-text": "#A7987A", "property-text": "#B09E7C"},
    "ui": {
        "ui-panel":     "#0D1610",   # sidebar, panel, terminal
        "ui-text":      "#B09E7C",   # sidebar and widget text
        "ui-label":     "#92876E",   # section titles, status bar
        "ui-muted":     "#8B816A",   # inactive icons, placeholders
        "ui-disabled":  "#746954",   # disabled and git-ignored items
        "ui-control":   "#6B746A",   # input borders, scrollbar
        "ui-divider":   "#17201A",
        "ui-guide":     "#1E2721",
        "ui-hover":     "#151E18",
        "ui-inactive":  "#18201A",   # selection in an unfocused list
        "ui-button":    "#212A24",   # secondary button
        "ui-accent":    "#BC8C39",   # primary button
        "ui-on-accent": "#09110B",   # text on an accent
        "ui-shadow":    "#010502",
    },
    "terminal": {
        "term-black": "#424B44",
        "term-bright-black": "#8B816A",
        "term-white": "#B09E7C",
        "term-bright-white": "#CAB792",
    },
    # Softer than Ochre's limits; see LIMITS in tools/check.py.
    "limits": {
        "fg": 7, "fg-dim": 5.5, "comment-text": 5, "accent": 5,
        "highlight": 4, "glare": {"fg": 8, "fg-bright": 9.5},
        "blue": (0.03, 0.34, 0.40),
    },
    "terminal_ui": {
        "background": "#0D1610",
        "cursor-text": "#09110B",
        "selection-foreground": "#BBA883",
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
        "#D9BB8B",  # bg-raised (a step past the current line)
        "#D8B178",  # region
        "#BFA272",  # border
        "#A48A65",  # guide
        "#5E5548",  # faint
        "#554A3E",  # comment
        "#433C33",  # fg-dim
        "#2D2316",  # fg
        "#1A1206",  # fg-bright
    ],
    "accents": {
        "ochre":     "#603900",
        "verdigris": "#013E3C",
        "lichen":    "#334E2F",
        "woad":      "#274A6B",
        "madder":    "#6E2E55",
        "sienna":    "#5E160C",
        "cinnabar":  "#8D1928",
    },
    "accent_steps": {
        "tint":   (0.836, 0.65),
        "muted":  (0.781, 1.00),
        "soft":   (0.045, 0.95),
        "strong": (-0.090, 0.95),
    },
    "tint_offsets": {"cinnabar": -0.018, "lichen": 0.018, "ochre": -0.018},
    # Fills are the pigment laid thin over the page, so they stay warm.
    "fill_page": 0.4,
    "fill_chroma": {"ochre": (0.088, 0.102)},
    # The page leaves less room for contrast, so match fills are lighter.
    "vscode_colors": {
        "diffEditor.removedTextBackground": "cinnabar/1C",
        "editor.findMatchBackground": "sienna/22",
        "editor.findMatchHighlightBackground": "sienna/1C",
        "peekViewResult.matchHighlightBackground": "sienna/22",
        "peekViewEditor.matchHighlightBackground": "sienna/22",
    },
    "syntax_text": {"comment-text": "#51453A", "doc-text": "#41382C", "property-text": "#3A3226"},
    "ui": {
        "ui-panel":     "#E0C292",
        "ui-text":      "#3A3226",
        "ui-label":     "#4E4539",
        "ui-muted":     "#52493D",
        "ui-disabled":  "#6D6457",
        "ui-control":   "#736551",   # input borders, scrollbar
        "ui-divider":   "#CBAD7D",
        "ui-guide":     "#D1B383",
        "ui-hover":     "#D7B887",
        "ui-inactive":  "#D4B686",
        "ui-button":    "#C8AB7B",
        "ui-accent":    "#4F3002",
        "ui-on-accent": "#F4E1C5",
        "ui-shadow":    "#A48A65",
    },
    "terminal": {
        "term-black": "#2D2316",
        "term-bright-black": "#574E42",
        "term-white": "#3A3226",
        "term-bright-white": "#1A1206",
    },
    "terminal_ui": {
        "background": "#E0C292",
        "cursor-text": "#F4E1C5",
        "selection-foreground": "#2D2316",
    },
}

VARIANTS = [OCHRE, OCHRE_DIM, OCHRE_LIGHT]
