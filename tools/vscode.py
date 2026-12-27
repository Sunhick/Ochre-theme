"""VS Code themes, filled in from a template of palette roles."""

from palette import TERMINAL


def from_template(variant, p, template):
    """Fill a template (tools/sources/*.json) with a variant's colors.

    Colors in a template are palette roles, optionally with a hex alpha:
    "ochre" or "ochre/88".  An unknown role raises KeyError.
    """
    def color(spec):
        role, _, alpha = spec.partition("/")
        return p[role] + alpha

    def settings(s):
        return dict(s, foreground=color(s["foreground"])) if "foreground" in s else s

    colors = {k: color(v)
              for k, v in {**template["colors"], **variant.get("vscode_colors", {})}.items()}
    for name, *_ in TERMINAL:
        colors[f"terminal.ansi{name.capitalize()}"] = p[f"term-{name}"]
        colors[f"terminal.ansiBright{name.capitalize()}"] = p[f"term-bright-{name}"]
    return {
        "$schema": template["$schema"],
        "name": variant["label"],
        "type": variant["kind"],
        "semanticHighlighting": template["semanticHighlighting"],
        "colors": colors,
        "semanticTokenColors": {k: settings(v) if isinstance(v, dict) else color(v)
                                for k, v in template["semanticTokenColors"].items()},
        "tokenColors": [dict(r, settings=settings(r["settings"]))
                        for r in template["tokenColors"]],
    }


def file_name(variant):
    return f"{variant['theme']}-color-theme.json"
