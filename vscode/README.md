# Loam for VS Code

A soft twilight theme made for long sessions at night: warm charcoal
surfaces, warm cream text, and matte earthy accents. Body text
is about 10:1 against a softened, slightly washed-out background, syntax
accents are 6.0 to 9.0:1 and
comments are about 5:1.

The extension also includes **Earthenware**: Loam's base with matte
fired-clay accents (terracotta keywords, amber functions, teal strings, khaki
types, rose constants, blue parameters), checked against the same contrast
and color-blindness targets.

**Ochre** is the Ochre & Basalt palette used exactly as given, on a dark
olive-gray. It is not tuned to the contrast targets.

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
| `bg-deep` | `#2A2522` | 0.269 / 0.009 / 53° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#312D2A` | 0.300 / 0.008 / 59° | 1.0:1 | Editor background |
| `bg-hl` | `#3A342F` | 0.330 / 0.012 / 62° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#413C38` | 0.360 / 0.010 / 61° | 1.3:1 | Popups, mode line, tooltips |
| `region` | `#4C4742` | 0.401 / 0.011 / 68° | 1.5:1 | Selection, matching paren |
| `border` | `#57514B` | 0.439 / 0.013 / 67° | 1.7:1 | Borders, dividers, whitespace marks |
| `guide` | `#6C655D` | 0.511 / 0.015 / 71° | 2.4:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8A847B` | 0.616 / 0.015 / 78° | 3.7:1 | Line numbers, inlay hints |
| `comment` | `#A79F92` | 0.706 / 0.021 / 80° | 5.2:1 | Comments (italic) |
| `fg-dim` | `#C4BBAA` | 0.795 / 0.026 / 83° | 7.2:1 | Docs, operators, punctuation |
| `fg` | `#E4DAC2` | 0.890 / 0.034 / 88° | 9.8:1 | Body text |
| `fg-bright` | `#F6EED8` | 0.950 / 0.030 / 90° | 11.8:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.755 / 0.116 / 28° | `#492F2B` | `#683832` | `#BF7369` | `#F09286` | `#FFAEA3` | 6.0:1 | Errors, deletions |
| `clay` | 0.784 / 0.064 / 4° | `#453639` | `#5E4349` | `#B18690` | `#DDA8B4` | `#F0C1CB` | 6.7:1 | Keywords, tags, prompts |
| `copper` | 0.785 / 0.085 / 55° | `#47372C` | `#614430` | `#B78868` | `#E4AB84` | `#F5C4A2` | 6.8:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.860 / 0.088 / 84° | `#423928` | `#594929` | `#C1A774` | `#ECCD8E` | `#FEE5B3` | 8.9:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.765 / 0.082 / 111° | `#3B3C2B` | `#4D4E2E` | `#909260` | `#B5B87A` | `#CBCE99` | 6.6:1 | Functions and methods |
| `sage` | 0.855 / 0.064 / 160° | `#36443C` | `#3F584A` | `#8CB49D` | `#ACDDC1` | `#C8F2DA` | 9.0:1 | Strings, additions |
| `slate` | 0.770 / 0.052 / 225° | `#303D42` | `#395059` | `#7395A3` | `#91BCCE` | `#ADD1E0` | 6.7:1 | Parameters, properties, links, info |
| `plum` | 0.781 / 0.064 / 305° | `#3D3844` | `#50475D` | `#9A8AAD` | `#C1AED9` | `#D6C5EB` | 6.7:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.350 and `muted` at L 0.415 for every hue; `soft` -0.120 and `strong` +0.070 from each accent's base lightness.

#### Earthenware (dark)

![Earthenware palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette-earthenware.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#2A2522` | 0.269 / 0.009 / 53° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#312D2A` | 0.300 / 0.008 / 59° | 1.0:1 | Editor background |
| `bg-hl` | `#3A342F` | 0.330 / 0.012 / 62° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#413C38` | 0.360 / 0.010 / 61° | 1.3:1 | Popups, mode line, tooltips |
| `region` | `#4C4742` | 0.401 / 0.011 / 68° | 1.5:1 | Selection, matching paren |
| `border` | `#57514B` | 0.439 / 0.013 / 67° | 1.7:1 | Borders, dividers, whitespace marks |
| `guide` | `#6C655D` | 0.511 / 0.015 / 71° | 2.4:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8A847B` | 0.616 / 0.015 / 78° | 3.7:1 | Line numbers, inlay hints |
| `comment` | `#A79F92` | 0.706 / 0.021 / 80° | 5.2:1 | Comments (italic) |
| `fg-dim` | `#C4BBAA` | 0.795 / 0.026 / 83° | 7.2:1 | Docs, operators, punctuation |
| `fg` | `#E4DAC2` | 0.890 / 0.034 / 88° | 9.8:1 | Body text |
| `fg-bright` | `#F6EED8` | 0.950 / 0.030 / 90° | 11.8:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.742 / 0.115 / 27° | `#492F2C` | `#683833` | `#BA6F67` | `#EB8E84` | `#FBA99F` | 5.7:1 | Errors, deletions |
| `clay` | 0.800 / 0.080 / 31° | `#483531` | `#63423C` | `#BF897F` | `#EDAB9E` | `#FEC4B9` | 7.1:1 | Keywords, tags, prompts |
| `copper` | 0.780 / 0.064 / 140° | `#343E33` | `#41513D` | `#819B7B` | `#A2C29B` | `#BCD7B5` | 7.0:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.850 / 0.060 / 91° | `#3E3A2E` | `#534B35` | `#B3A783` | `#DCCDA1` | `#F1E4BE` | 8.6:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.745 / 0.082 / 86° | `#413A2A` | `#584A2C` | `#9B8556` | `#C4A96F` | `#D7C08F` | 6.0:1 | Functions and methods |
| `sage` | 0.851 / 0.049 / 173° | `#37433F` | `#415750` | `#8EB0A5` | `#AED9CB` | `#CAEEE2` | 8.8:1 | Strings, additions |
| `slate` | 0.780 / 0.051 / 243° | `#333C43` | `#3E4E5B` | `#7C96AB` | `#9CBCD6` | `#B7D2E8` | 6.9:1 | Parameters, properties, links, info |
| `plum` | 0.761 / 0.068 / 358° | `#45363B` | `#5E434C` | `#AA7E8C` | `#D6A0B1` | `#E8B8C7` | 6.2:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.350 and `muted` at L 0.415 for every hue; `soft` -0.120 and `strong` +0.070 from each accent's base lightness.

#### Ochre (dark)

![Ochre palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette-ochre.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#141412` | 0.190 / 0.004 / 107° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#1E1E1B` | 0.234 / 0.006 / 107° | 1.0:1 | Editor background |
| `bg-hl` | `#262622` | 0.267 / 0.007 / 107° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#262622` | 0.267 / 0.007 / 107° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#30302B` | 0.307 / 0.009 / 107° | 1.3:1 | Selection, matching paren |
| `border` | `#3A3A34` | 0.346 / 0.010 / 107° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#4A4A43` | 0.407 / 0.011 / 107° | 1.9:1 | Active indent guide, scrollbar thumb |
| `faint` | `#595750` | 0.456 / 0.011 / 94° | 2.3:1 | Line numbers, inlay hints |
| `comment` | `#807C73` | 0.587 / 0.014 / 87° | 4.0:1 | Comments (italic) |
| `fg-dim` | `#B0ABA0` | 0.742 / 0.017 / 86° | 7.3:1 | Docs, operators, punctuation |
| `fg` | `#E2E1D9` | 0.908 / 0.011 / 101° | 12.7:1 | Body text |
| `fg-bright` | `#F0EFE9` | 0.951 / 0.008 / 99° | 14.5:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.647 / 0.147 / 27° | `#401F1B` | `#602520` | `#A74A41` | `#D9665B` | `#E78378` | 4.8:1 | Errors, deletions |
| `clay` | 0.669 / 0.118 / 43° | `#3B2319` | `#582C1A` | `#A25C40` | `#D17B58` | `#E09577` | 5.3:1 | Keywords, tags, prompts |
| `copper` | 0.707 / 0.079 / 140° | `#232D20` | `#2D4028` | `#688660` | `#87AD7E` | `#A1C198` | 6.6:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.790 / 0.062 / 92° | `#2E2A1E` | `#413A23` | `#A19570` | `#C9BA8D` | `#DDD1AA` | 8.7:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.777 / 0.104 / 73° | `#352715` | `#4E3510` | `#B28952` | `#DFAC68` | `#F1C48B` | 8.1:1 | Functions and methods |
| `sage` | 0.691 / 0.058 / 173° | `#202D29` | `#274038` | `#598275` | `#76A898` | `#92BCAE` | 6.2:1 | Strings, additions |
| `slate` | 0.678 / 0.054 / 249° | `#232B33` | `#2D3C4B` | `#5F778E` | `#7E9BB8` | `#97B0C9` | 5.8:1 | Parameters, properties, links, info |
| `plum` | 0.672 / 0.090 / 0° | `#372329` | `#512E39` | `#975F70` | `#C47E93` | `#D597A9` | 5.4:1 | Numbers, constants, enum members |

These colors are used exactly as given and are not tuned to the contrast and color-blindness targets.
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
