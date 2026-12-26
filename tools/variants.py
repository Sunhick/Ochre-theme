"""Ochre variants.

Each variant gives OKLCH values (or exact "#RRGGBB" colors); tools/palette.py
supplies the roles and accent hues.  Adding a light theme means adding one
entry to VARIANTS with an inverted ramp: light backgrounds, dark text,
accents around L 0.50, tints near L 0.95.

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
  syntax_text   optional {"comment-text"|"doc-text": spec} to color comments
                apart from the neutral comment gray
  exact         optional; colors used as given, tuning checks skipped
  vscode_source optional path of a VS Code theme file to copy verbatim
  terminal      optional 16 exact ANSI colors
  terminal_ui   optional exact terminal background/foreground/cursor colors
"""

# Ochre: the "Ochre & Basalt" theme as given, with its surfaces washed out:
# every background and border is lifted by one OKLCH lightness step
# (+0.046) so the editor sits at L 0.280; text, comments, line numbers and
# accents are unchanged.  VS Code uses tools/sources/ochre.json verbatim and
# the colors below are its hex values, so Emacs, Chrome and the terminals
# match it.  It is not tuned to the contrast, color-blindness or
# design-language targets (tools/check.py skips those for exact variants).
OCHRE = {
    "id": "ochre",
    "theme": "ochre",
    "label": "Ochre",
    "kind": "dark",
    "description": "Ochre and basalt, washed out: fired-clay accents on olive-gray",
    "exact": True,
    "vscode_source": "tools/sources/ochre.json",
    "neutrals": [
        "#1E1F1D",  # bg-deep: activity bar, status bar, title bar
        "#292926",  # bg: editor
        "#32312D",  # bg-hl: current line
        "#32312D",  # bg-raised: widgets, popups
        "#3C3C37",  # region: selection
        "#464640",  # border
        "#565750",  # guide: active indent guide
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
    "accent_steps": {
        "tint":   (0.350, 0.35),
        "muted":  (0.415, 0.60),
        "soft":   (-0.120, 0.85),
        "strong": (0.070, 0.85),
    },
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
        "background": "#242421",
        "foreground": "#E2E1D9",
        "cursor": "#DFAC68",
        "cursor-text": "#1E1F1D",
        "selection-foreground": "#E2E1D9",
    },
}

VARIANTS = [OCHRE]
