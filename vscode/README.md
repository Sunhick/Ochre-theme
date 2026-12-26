# Ochre for VS Code

The Ochre & Basalt palette with its surfaces washed out: a soft olive-gray
background (`#292926`), cool cream-gray text and fired-clay accents. Text,
comments and accents are used exactly as given.

| Role                                  | Color      |
|---------------------------------------|------------|
| Keywords, tags                        | Terracotta `#D17B58` |
| Functions, cursor, active tab, badges | Amber `#DFAC68` |
| Strings, links                        | Teal `#76A898` |
| Types, classes, namespaces            | Khaki `#C9BA8D` |
| Numbers, constants                    | Rose `#C47E93` |
| Escapes, regex, macros                | Blue `#7E9BB8` |
| Errors, deletions                     | Red `#D9665B` |
| Comments (italic)                     | Gray `#807C73` |

Body text is 11.1:1 against the background. Because the colors were made for
a darker background, errors (4.2:1) and comments (3.5:1) are below the usual
4.5:1 target and line numbers (2.0:1) below 3:1; they are kept as given.

## Palette

<!-- BEGIN GENERATED PALETTE -->
#### Ochre (dark)

![Ochre palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette-ochre.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#1E1F1D` | 0.237 / 0.004 / 129° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#292926` | 0.280 / 0.005 / 107° | 1.0:1 | Editor background |
| `bg-hl` | `#32312D` | 0.313 / 0.007 / 95° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#32312D` | 0.313 / 0.007 / 95° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#3C3C37` | 0.354 / 0.008 / 107° | 1.3:1 | Selection, matching paren |
| `border` | `#464640` | 0.392 / 0.010 / 107° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#565750` | 0.454 / 0.011 / 113° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#595750` | 0.456 / 0.011 / 94° | 2.0:1 | Line numbers, inlay hints |
| `comment` | `#807C73` | 0.587 / 0.014 / 87° | 3.5:1 | Comments (italic) |
| `fg-dim` | `#B0ABA0` | 0.742 / 0.017 / 86° | 6.4:1 | Docs, operators, punctuation |
| `fg` | `#E2E1D9` | 0.908 / 0.011 / 101° | 11.1:1 | Body text |
| `fg-bright` | `#F0EFE9` | 0.951 / 0.008 / 99° | 12.7:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.647 / 0.147 / 27° | `#52302C` | `#743731` | `#A74A41` | `#D9665B` | `#E78378` | 4.2:1 | Errors, deletions |
| `clay` | 0.669 / 0.118 / 43° | `#4D3329` | `#6C3E2B` | `#A25C40` | `#D17B58` | `#E09577` | 4.6:1 | Keywords, tags, prompts |
| `copper` | 0.707 / 0.079 / 140° | `#333E30` | `#3E5239` | `#688660` | `#87AD7E` | `#A1C198` | 5.8:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.790 / 0.062 / 92° | `#3F3A2D` | `#534B34` | `#A19570` | `#C9BA8D` | `#DDD1AA` | 7.6:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.777 / 0.104 / 73° | `#463825` | `#604622` | `#B28952` | `#DFAC68` | `#F1C48B` | 7.1:1 | Functions and methods |
| `sage` | 0.691 / 0.058 / 173° | `#303E39` | `#38524A` | `#598275` | `#76A898` | `#92BCAE` | 5.4:1 | Strings, additions |
| `slate` | 0.678 / 0.054 / 249° | `#333C44` | `#3E4E5D` | `#5F778E` | `#7E9BB8` | `#97B0C9` | 5.0:1 | Parameters, properties, links, info |
| `plum` | 0.672 / 0.090 / 0° | `#49343A` | `#643F4A` | `#975F70` | `#C47E93` | `#D597A9` | 4.7:1 | Numbers, constants, enum members |

These colors are used exactly as given and are not tuned to the contrast and color-blindness targets.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension ochre-theme-3.0.0.vsix
```

Then pick **Ochre** from *Preferences: Color Theme*.
