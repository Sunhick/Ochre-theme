# Loam for VS Code

A soft twilight theme made for long sessions at night: warm charcoal
surfaces, warm cream text, and matte earthy accents. Body text
is about 10:1 against the background, syntax accents are 7.2 to 8.7:1 and
comments are about 5:1.

This is the VS Code port of the
[Loam Emacs theme](https://github.com/Sunhick/midnight-theme) and uses
the same palette. The design language is described in the
[main README](https://github.com/Sunhick/midnight-theme#design-language).

## Syntax roles

| Role                                                      | Color     |
|-----------------------------------------------------------|-----------|
| Keywords, special forms, `export`                         | `clay`    |
| Functions and methods, HTML tags, CSS selectors           | `moss`    |
| Strings, quoted config values                             | `sage`    |
| Types, classes, config sections, warnings, commit subject | `amber`   |
| Numbers, constants, enum members                          | `plum`    |
| Parameters, properties, attributes, config keys           | `slate`   |
| Builtins, macros, decorators, escapes, self               | `copper`  |
| Errors, deletions, `!important`                           | `rose`    |
| Comments (italic), git hashes                             | `comment` |
| Operators and punctuation                                 | `fg-dim`  |

Grammars name the same idea differently (Go scopes `int` as
`storage.type.numeric.go`, C# as `keyword.type.int.cs`), so the theme has
per-language rules that map each grammar back onto these roles. Covered:
Python, JavaScript, TypeScript, JSX, Go, Rust, C, C++, Java, C#, PHP, Ruby,
Swift, Lua, Emacs Lisp, Clojure, Common Lisp, shell, Makefile, Dockerfile,
PowerShell, SQL, HTML, CSS, SCSS, Less, JSON, YAML, TOML, XML and Markdown.

Config files are covered too: `.ini`, `.conf`, `.cfg`, `.properties`,
`.gitconfig`, `.editorconfig`, `.env`, `.gitignore`, commit messages and
rebase todo lists. Section headers are `amber`, keys `slate`, quoted values
`sage`, numbers `plum` and keywords such as `export` `clay`. Unquoted values
stay in body text because the INI grammar gives them no scope.

Semantic highlighting is on, so language servers (TypeScript, Rust, Go, C#,
Java, Python with Pylance) get type-aware colors using the same roles.

### Emacs Lisp

VS Code has no built-in Emacs Lisp grammar, so `.el` files open as plain
text with any theme. Install
[Emacs Lisp Syntax Highlighting](https://marketplace.visualstudio.com/items?itemName=monadica.elisp-vscode-grammar)
(`monadica.elisp-vscode-grammar`); this theme has rules for its scopes.
Colors follow Emacs's own font-lock: special forms in `clay`, `:keywords`
and quote marks in `copper`, `nil`/`t` and numbers in `plum`, `defvar` and
`defcustom` names in `slate`, and definition names in `moss`. Calls stay in
body text, as in Emacs.

## Palette

<!-- BEGIN GENERATED PALETTE -->
#### Loam (dark)

![Loam palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette-dark.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#241F1C` | 0.245 / 0.010 / 55° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#2C2723` | 0.277 / 0.011 / 58° | 1.0:1 | Editor background |
| `bg-hl` | `#342E2A` | 0.307 / 0.012 / 60° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#3C3630` | 0.337 / 0.013 / 62° | 1.2:1 | Popups, mode line, tooltips |
| `region` | `#474039` | 0.377 / 0.015 / 65° | 1.4:1 | Selection, matching paren |
| `border` | `#534C44` | 0.420 / 0.016 / 68° | 1.7:1 | Borders, dividers, whitespace marks |
| `guide` | `#675F55` | 0.490 / 0.018 / 72° | 2.4:1 | Active indent guide, scrollbar thumb |
| `faint` | `#837A6F` | 0.585 / 0.020 / 76° | 3.5:1 | Line numbers, inlay hints |
| `comment` | `#A09788` | 0.680 / 0.024 / 80° | 5.1:1 | Comments (italic) |
| `fg-dim` | `#C2B8A4` | 0.785 / 0.030 / 84° | 7.5:1 | Docs, operators, punctuation |
| `fg` | `#E2D7BC` | 0.880 / 0.038 / 88° | 10.3:1 | Body text |
| `fg-bright` | `#F3EBD4` | 0.940 / 0.032 / 90° | 12.4:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.755 / 0.115 / 28° | `#4B302C` | `#72423C` | `#BF7369` | `#F09286` | `#FFAEA2` | 6.4:1 | Errors, deletions |
| `clay` | 0.790 / 0.064 / 14° | `#433334` | `#65494B` | `#B4888B` | `#E1AAAE` | `#F3C3C6` | 7.4:1 | Keywords, tags, prompts |
| `copper` | 0.785 / 0.085 / 56° | `#443429` | `#674A35` | `#B78868` | `#E4AB84` | `#F5C4A2` | 7.4:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.830 / 0.088 / 84° | `#403725` | `#5F4F2E` | `#B89E6B` | `#E2C384` | `#F6DBA5` | 8.7:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.805 / 0.082 / 120° | `#363A2A` | `#4D5536` | `#94A170` | `#B8C88C` | `#D0DDAA` | 8.2:1 | Functions and methods |
| `sage` | 0.790 / 0.064 / 160° | `#2E3C34` | `#3F584A` | `#78A08A` | `#97C8AD` | `#B3DDC5` | 7.9:1 | Strings, additions |
| `slate` | 0.785 / 0.052 / 225° | `#2E3A3F` | `#3F555E` | `#779AA8` | `#96C1D2` | `#B1D6E5` | 7.6:1 | Parameters, properties, links, info |
| `plum` | 0.780 / 0.064 / 322° | `#3E343F` | `#5B4A5E` | `#A288A6` | `#CBAAD0` | `#DFC3E3` | 7.2:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.340 and `muted` at L 0.435 for every hue; `soft` -0.120 and `strong` +0.070 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension loam-theme-3.0.0.vsix
```

Then pick **Loam** from *Preferences: Color Theme*.

To try it without installing, open the `vscode` folder in VS Code and press
`F5`. That starts an Extension Development Host with the theme available.
