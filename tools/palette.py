"""Palette roles shared by every Ochre variant.

A variant (tools/variants.py) gives the color of each step.  The roles
below are the same for every variant, so editor templates are written once
against role names.

Neutral roles, from the editor's background toward its text:

  bg-deep    window chrome: frame, tab strip, status bar, code blocks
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

import math

from colorspace import contrast, oklab, oklch, oklch_of

NEUTRAL_ROLES = [
    "bg-deep", "bg", "bg-hl", "bg-raised", "region", "border",
    "guide", "faint", "comment", "fg-dim", "fg", "fg-bright",
]

ACCENT_STEPS = ["tint", "muted", "soft", "base", "strong"]

# (name, default OKLCH hue, role).  Each accent is named after the mineral or
# plant pigment it is modelled on, and keeps its meaning in every editor and
# every language.
ACCENTS = [
    ("ochre",      79, "Keywords, tags, headings, warnings, cursor, UI accent"),
    ("verdigris", 193, "Functions, methods, builtins, decorators"),
    ("lichen",    125, "Strings, additions"),
    ("woad",      257, "Types, classes, namespaces, links, info"),
    ("madder",    355, "Numbers, constants, enum members"),
    ("sienna",     50, "Escapes, regex, macros, search matches, bold"),
    ("cinnabar",   27, "Errors, deletions"),
]


# Terminal ANSI colors, shared by Emacs, VS Code, Ghostty and iTerm2 so every
# terminal shows the same 16 colors.  Bright colors are each accent's strong
# step.  Variants set black and white themselves: neither may vanish into
# the terminal background.
TERMINAL = [
    ("black", "faint", "comment"),
    ("red", "cinnabar", "cinnabar-strong"),
    ("green", "lichen", "lichen-strong"),
    ("yellow", "ochre", "ochre-strong"),
    ("blue", "woad", "woad-strong"),
    ("magenta", "madder", "madder-strong"),
    ("cyan", "verdigris", "verdigris-strong"),
    ("white", "fg-dim", "fg-bright"),
]


# Syntax text roles and the neutral each one falls back to.
SYNTAX_TEXT = {"comment-text": "comment", "doc-text": "fg-dim", "property-text": "fg"}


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
            step_hue = hue
            if step == "base":
                sL, sC = L, C
            elif step in ("tint", "muted"):
                sL, sC = steps[step][0], C * steps[step][1]
                sL += variant.get("tint_offsets", {}).get(name, 0.0)
                page = variant.get("fill_page", 0)
                if page:
                    a, b = (page * bg + (1 - page) * sC * f(math.radians(hue))
                            for bg, f in zip(oklab(p["bg"])[1:], (math.cos, math.sin)))
                    sC, step_hue = math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360
                if name in variant.get("fill_chroma", {}):
                    sC = variant["fill_chroma"][name][step == "muted"]
            else:
                sL, sC = L + steps[step][0], C * steps[step][1]
            p[accent_key(name, step)] = exact if (exact and step == "base") else oklch(sL, sC, step_hue)
    # Syntax-only text roles.  They default to the neutral comment and doc
    # grays; a variant may give comments their own color without changing
    # the UI text that also uses those grays.
    for role, default in SYNTAX_TEXT.items():
        spec = variant.get("syntax_text", {}).get(role)
        p[role] = (spec.upper() if isinstance(spec, str) else oklch(*spec)) if spec else p[default]
    for name, normal, bright in TERMINAL:
        p[f"term-{name}"] = p[normal]
        p[f"term-bright-{name}"] = p[bright]
    p.update(variant.get("terminal", {}))
    p.update(variant.get("ui", {}))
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
