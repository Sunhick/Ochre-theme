"""Palette roles shared by every Ochre variant.

A variant (tools/variants.py) says how light, how saturated and, for
neutrals, which hue each step is.  The roles below and the accent hues are
the same for every variant, so editor templates are written once against
role names.

Neutral roles, from the editor's background toward its text:

  bg-deep    window chrome: sidebars, tab strip, status bar, code blocks
  bg         editor background
  bg-hl      current line, inputs, header line
  bg-raised  popups, mode line, tooltips
  region     selection
  border     borders and dividers
  guide      active indent guide, scrollbar thumb
  faint      line numbers, inlay hints
  comment    comments
  fg-dim     docs, operators, punctuation
  fg         body text
  fg-bright  emphasis, selected items

Accent steps, from the background toward the text:

  NAME-tint    subtle background (diff lines, lazy search matches)
  NAME-muted   stronger background (changed words, badges)
  NAME-soft    secondary text (gutters, hints, inactive accents)
  NAME         syntax color
  NAME-strong  emphasis text (terminal bright colors, text on muted)
"""

from colorspace import contrast, oklch, oklch_of

NEUTRAL_ROLES = [
    "bg-deep", "bg", "bg-hl", "bg-raised", "region", "border",
    "guide", "faint", "comment", "fg-dim", "fg", "fg-bright",
]

ACCENT_STEPS = ["tint", "muted", "soft", "base", "strong"]

# (name, OKLCH hue, role).  Warm earthy hues: keywords in the red family,
# functions yellow-green, strings green, types yellow, constants mauve,
# builtins and special characters orange, properties a muted blue.  Each hue
# keeps its meaning in every editor and every language.
ACCENTS = [
    ("rose",  28, "Errors, deletions"),
    ("clay",   4, "Keywords, tags, prompts"),
    ("copper",  56, "Builtins, macros, decorators, escapes, self"),
    ("amber",  84, "Types, classes, warnings, cursor, headings"),
    ("moss", 110, "Functions and methods"),
    ("sage", 160, "Strings, additions"),
    ("slate", 225, "Parameters, properties, links, info"),
    ("plum", 305, "Numbers, constants, enum members"),
]


# Terminal ANSI colors, shared by Emacs, VS Code, Ghostty and iTerm2 so every
# terminal shows the same 16 colors.  Green is the yellow-green moss and
# cyan is sage, so terminal greens match the editor's functions and strings.  Bright colors are each accent's strong
# step.  Black is `faint` rather than a surface color, so text printed in
# black stays readable.
TERMINAL = [
    ("black", "faint", "comment"),
    ("red", "rose", "rose-strong"),
    ("green", "moss", "moss-strong"),
    ("yellow", "amber", "amber-strong"),
    ("blue", "slate", "slate-strong"),
    ("magenta", "plum", "plum-strong"),
    ("cyan", "sage", "sage-strong"),
    ("white", "fg-dim", "fg-bright"),
]


# Syntax text roles and the neutral each one falls back to.
SYNTAX_TEXT = {"comment-text": "comment", "doc-text": "fg-dim"}


def terminal_keys():
    """The 16 ANSI palette keys in index order (0-7 normal, 8-15 bright)."""
    return ([f"term-{n}" for n, *_ in TERMINAL]
            + [f"term-bright-{n}" for n, *_ in TERMINAL])


def accent_key(name, step):
    return name if step == "base" else f"{name}-{step}"


def build(variant):
    """Resolve a variant into {role: '#RRGGBB'}.

    Neutrals are (L, C, hue).  Accent backgrounds (tint, muted) use one
    lightness for every hue so diff and search backgrounds line up; text
    steps (soft, strong) are offsets from each accent's own base.
    """
    p = {}
    for role, spec in zip(NEUTRAL_ROLES, variant["neutrals"]):
        p[role] = spec.upper() if isinstance(spec, str) else oklch(*spec)
    steps = variant["accent_steps"]
    for name, hue, _ in ACCENTS:
        spec = variant["accents"][name]
        if isinstance(spec, str):          # an exact color: derive its steps
            exact = spec.upper()
            L, C, hue = oklch_of(exact)
        else:
            exact = None
            L, C, *own_hue = spec
            hue = own_hue[0] if own_hue else hue
        for step in ACCENT_STEPS:
            if step == "base":
                sL, sC = L, C
            elif step in ("tint", "muted"):
                sL, sC = steps[step][0], C * steps[step][1]
                sL += variant.get("tint_offsets", {}).get(name, 0.0)
            else:
                sL, sC = L + steps[step][0], C * steps[step][1]
            p[accent_key(name, step)] = exact if (exact and step == "base") else oklch(sL, sC, hue)
    # Syntax-only text roles.  They default to the neutral comment and doc
    # grays; a variant may give comments their own color without changing
    # the UI text that also uses those grays.
    for role, default in SYNTAX_TEXT.items():
        spec = variant.get("syntax_text", {}).get(role)
        p[role] = (spec.upper() if isinstance(spec, str) else oklch(*spec)) if spec else p[default]
    exact_terminal = variant.get("terminal")      # optional 16 exact colors
    for i, (name, normal, bright) in enumerate(TERMINAL):
        p[f"term-{name}"] = exact_terminal[i].upper() if exact_terminal else p[normal]
        p[f"term-bright-{name}"] = exact_terminal[i + 8].upper() if exact_terminal else p[bright]
    return p


def ratio(p, name, against="bg"):
    return contrast(p[name], p[against])


if __name__ == "__main__":
    import variants
    for v in variants.VARIANTS:
        p = build(v)
        print(f"# {v['label']}")
        for role in NEUTRAL_ROLES:
            print(f"  {role:10} {p[role]}  {ratio(p, role):5.2f}:1")
        for name, *_ in ACCENTS:
            steps = "  ".join(p[accent_key(name, s)] for s in ACCENT_STEPS)
            print(f"  {name:8} {steps}  base {ratio(p, name):5.2f}:1")
