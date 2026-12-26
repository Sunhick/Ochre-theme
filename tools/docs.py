"""Palette tables for the READMEs, one section per variant."""

from colorspace import oklch_of
from palette import ACCENTS, ACCENT_STEPS, NEUTRAL_ROLES, accent_key, ratio

NEUTRAL_USE = {
    "bg-deep": "Sidebars, tab strip, status bar, code blocks",
    "bg": "Editor background",
    "bg-hl": "Current line, inputs, header line",
    "bg-raised": "Popups, mode line, tooltips",
    "region": "Selection, matching paren",
    "border": "Borders, dividers, whitespace marks",
    "guide": "Active indent guide, scrollbar thumb",
    "faint": "Line numbers, inlay hints",
    "comment": "Comments (italic)",
    "fg-dim": "Docs, operators, punctuation",
    "fg": "Body text",
    "fg-bright": "Emphasis, selected items",
}


def section(variant, p, image):
    v = variant
    lines = [
        "",
        f"#### {v['label']} ({v['kind']})",
        "",
        f"![{v['label']} palette]({image})",
        "",
        "Contrast is the WCAG 2 ratio against `bg`.",
        "",
        "| Role | Hex | OKLCH L / C / H | Contrast | Used for |",
        "|------|-----|-----------------|----------|----------|",
    ]
    for role in NEUTRAL_ROLES:
        L, C, h = oklch_of(p[role]); h = round(h)
        lines.append(f"| `{role}` | `{p[role]}` | {L:.3f} / {C:.3f} / {h}° | "
                     f"{ratio(p, role):.1f}:1 | {NEUTRAL_USE[role]} |")
    steps = " | ".join(ACCENT_STEPS)
    lines += [
        "",
        f"| Accent | OKLCH L / C / H | {steps} | Contrast | Used for |",
        "|--------|-----------------|" + "|".join("---" for _ in ACCENT_STEPS)
        + "|----------|----------|",
    ]
    for name, hue, use in ACCENTS:
        L, C, hue = oklch_of(p[name]); hue = round(hue)
        cells = " | ".join(f"`{p[accent_key(name, s)]}`" for s in ACCENT_STEPS)
        lines.append(f"| `{name}` | {L:.3f} / {C:.3f} / {hue}° | {cells} | "
                     f"{ratio(p, name):.1f}:1 | {use} |")
    if v.get("exact"):
        lines += ["", "These colors are used exactly as given and are not tuned to the "
                  "contrast and color-blindness targets.", ""]
    else:
        st = v["accent_steps"]
        lines += ["", f"Accent steps: `tint` at L {st['tint'][0]:.3f} and `muted` at L "
                  f"{st['muted'][0]:.3f} for every hue; `soft` {st['soft'][0]:+.3f} and "
                  f"`strong` {st['strong'][0]:+.3f} from each accent's base lightness.", ""]
    return "\n".join(lines)


BEGIN = "<!-- BEGIN GENERATED PALETTE -->"
END = "<!-- END GENERATED PALETTE -->"


def replace_block(text, body):
    i = text.index(BEGIN) + len(BEGIN)
    j = text.index(END)
    return text[:i] + body + text[j:]
