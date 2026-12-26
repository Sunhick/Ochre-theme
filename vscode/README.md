# Loam for VS Code

A soft twilight theme made for long sessions at night: warm charcoal
surfaces, warm cream text, and matte earthy accents. Body text
is about 10:1 against the background, syntax accents are 7.1 to 9.8:1 and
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
| `bg-hl` | `#342E29` | 0.307 / 0.012 / 60° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#3C3631` | 0.337 / 0.013 / 62° | 1.2:1 | Popups, mode line, tooltips |
| `region` | `#474039` | 0.377 / 0.015 / 65° | 1.4:1 | Selection, matching paren |
| `border` | `#534C44` | 0.420 / 0.016 / 68° | 1.7:1 | Borders, dividers, whitespace marks |
| `guide` | `#675F56` | 0.490 / 0.018 / 72° | 2.4:1 | Active indent guide, scrollbar thumb |
| `faint` | `#837A6F` | 0.585 / 0.020 / 76° | 3.5:1 | Line numbers, inlay hints |
| `comment` | `#A09788` | 0.680 / 0.024 / 80° | 5.1:1 | Comments (italic) |
| `fg-dim` | `#C2B8A4` | 0.785 / 0.030 / 84° | 7.5:1 | Docs, operators, punctuation |
| `fg` | `#E2D7BC` | 0.880 / 0.038 / 88° | 10.3:1 | Body text |
| `fg-bright` | `#F3EBD4` | 0.940 / 0.032 / 90° | 12.4:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.755 / 0.115 / 28° | `#472C28` | `#6E3E38` | `#BF7369` | `#F09286` | `#FFAEA3` | 6.4:1 | Errors, deletions |
| `clay` | 0.785 / 0.064 / 4° | `#423336` | `#64484E` | `#B18690` | `#DDA8B4` | `#F0C1CB` | 7.3:1 | Keywords, tags, prompts |
| `copper` | 0.785 / 0.085 / 56° | `#443429` | `#674A35` | `#B78868` | `#E4AB84` | `#F5C4A2` | 7.4:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.860 / 0.088 / 84° | `#3F3726` | `#5F4F2E` | `#C1A774` | `#ECCD8E` | `#FEE5B3` | 9.6:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.765 / 0.082 / 110° | `#393928` | `#525434` | `#909260` | `#B5B87A` | `#CBCE99` | 7.1:1 | Functions and methods |
| `sage` | 0.855 / 0.064 / 160° | `#334139` | `#445D4F` | `#8CB49D` | `#ACDDC1` | `#C8F2DA` | 9.8:1 | Strings, additions |
| `slate` | 0.770 / 0.052 / 225° | `#2E3A3F` | `#3F555E` | `#7395A3` | `#91BCCE` | `#ADD1E0` | 7.2:1 | Parameters, properties, links, info |
| `plum` | 0.780 / 0.064 / 305° | `#3B3541` | `#564C62` | `#9A8AAD` | `#C1AED9` | `#D6C5EB` | 7.3:1 | Numbers, constants, enum members |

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
