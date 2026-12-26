# Ochre for VS Code

Two themes with the same earthy, fired-clay accents: **Ochre**, on a soft
olive-gray for the night, and **Ochre Light**, on book paper for the day.

| Role                                             | Color      | Ochre     | Ochre Light |
|--------------------------------------------------|------------|-----------|-------------|
| Keywords, tags                                   | Terracotta | `#E58D62` | `#8A4024`   |
| Functions, cursor, active tab, badges            | Amber      | `#E0AD67` | `#8D5B00`   |
| Strings                                          | Teal       | `#80B5A2` | `#2E6C60`   |
| Types, classes, namespaces                       | Khaki      | `#CBC09B` | `#6F6040`   |
| Numbers, constants                               | Rose       | `#D08BAB` | `#964E74`   |
| Escapes, regex, macros                           | Blue       | `#85A2C2` | `#4F6888`   |
| Errors, deletions                                | Red        | `#E8747B` | `#AE414B`   |
| Comments (italic)                                | Gray       | `#A8A398` | `#5F564B`   |

## Follow the system appearance

To switch between the two with your system's light and dark mode, add this
to `settings.json`:

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Ochre",
"workbench.preferredLightColorTheme": "Ochre Light"
```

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
| `faint` | `#74726B` | 0.552 / 0.011 / 94° | 3.0:1 | Line numbers, inlay hints |
| `comment` | `#938F86` | 0.651 / 0.014 / 87° | 4.5:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#B0ABA0` | 0.742 / 0.017 / 86° | 6.4:1 | Docs, operators, punctuation |
| `fg` | `#E2E1D9` | 0.908 / 0.011 / 101° | 11.1:1 | Body text |
| `fg-bright` | `#F0EFE9` | 0.951 / 0.008 / 99° | 12.7:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.695 / 0.144 / 18° | `#502A2C` | `#673033` | `#B6575D` | `#E8747B` | `#FC969A` | 5.0:1 | Errors, deletions |
| `clay` | 0.726 / 0.122 / 46° | `#503224` | `#653C28` | `#B56D4A` | `#E58D62` | `#FAAC87` | 5.8:1 | Keywords, tags, prompts |
| `copper` | 0.716 / 0.087 / 132° | `#343E2B` | `#3E4D32` | `#6F885A` | `#8FAF76` | `#ADC897` | 5.9:1 | Terminal green, nested brackets and headings |
| `amber` | 0.807 / 0.051 / 93° | `#3E3A2E` | `#4D4837` | `#A49A7C` | `#CBC09B` | `#E5DCBC` | 8.0:1 | Types, classes, namespaces |
| `moss` | 0.780 / 0.106 / 74° | `#483721` | `#5A4322` | `#B38A51` | `#E0AD67` | `#F7CA8F` | 7.2:1 | Functions, builtins, headings, warnings, cursor, UI accent |
| `sage` | 0.730 / 0.062 / 170° | `#31433D` | `#395249` | `#638E7F` | `#80B5A2` | `#A1CEBD` | 6.3:1 | Strings, additions |
| `slate` | 0.702 / 0.057 / 251° | `#323C47` | `#3B4958` | `#667D97` | `#85A2C2` | `#A3BCD8` | 5.5:1 | Escapes, regex, macros, links, info |
| `plum` | 0.716 / 0.093 / 350° | `#4A333D` | `#5D3C4B` | `#A36B85` | `#D08BAB` | `#E6A9C4` | 5.5:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 for every hue; `soft` -0.120 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#E8DDC5` | 0.900 / 0.034 / 86° | 1.2:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#F8EDD5` | 0.948 / 0.034 / 86° | 1.0:1 | Editor background |
| `bg-hl` | `#EEE3CB` | 0.918 / 0.034 / 86° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#EEE3CB` | 0.918 / 0.034 / 86° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#DDD2BA` | 0.866 / 0.034 / 86° | 1.3:1 | Selection, matching paren |
| `border` | `#D0C5AE` | 0.826 / 0.034 / 85° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#B5A99D` | 0.742 / 0.022 / 67° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8E8377` | 0.616 / 0.022 / 70° | 3.2:1 | Line numbers, inlay hints |
| `comment` | `#6A6055` | 0.495 / 0.021 / 70° | 5.3:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#5A5045` | 0.438 / 0.022 / 70° | 6.8:1 | Docs, operators, punctuation |
| `fg` | `#3A3026` | 0.317 / 0.022 / 67° | 11.1:1 | Body text |
| `fg-bright` | `#241C12` | 0.233 / 0.022 / 73° | 14.5:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.528 / 0.142 / 18° | `#FACECE` | `#FCB3B4` | `#C65C63` | `#AE414B` | `#8D2834` | 4.9:1 | Errors, deletions |
| `clay` | 0.462 / 0.109 / 41° | `#F7D8CD` | `#F4C0AD` | `#A1593E` | `#8A4024` | `#6C280C` | 6.4:1 | Keywords, tags, prompts |
| `copper` | 0.501 / 0.080 / 136° | `#D8E4D2` | `#C0D6B7` | `#668557` | `#4E6E3F` | `#375429` | 5.0:1 | Terminal green, nested brackets and headings |
| `amber` | 0.495 / 0.051 / 86° | `#E5DFD3` | `#D7CDB8` | `#867758` | `#6F6040` | `#55472A` | 5.3:1 | Types, classes, namespaces |
| `moss` | 0.514 / 0.110 / 72° | `#F0DCC4` | `#E9C89F` | `#A4732E` | `#8D5B00` | `#6C4501` | 5.0:1 | Functions, builtins, headings, warnings, cursor, UI accent |
| `sage` | 0.487 / 0.067 / 179° | `#D5EAE5` | `#B7DCD3` | `#4A8377` | `#2E6C60` | `#155247` | 5.3:1 | Strings, additions |
| `slate` | 0.511 / 0.059 / 255° | `#D7E1EE` | `#BFCFE5` | `#677F9F` | `#4F6888` | `#384F6C` | 4.9:1 | Escapes, regex, macros, links, info |
| `plum` | 0.523 / 0.107 / 349° | `#F4D6E4` | `#EFBDD5` | `#AE678B` | `#964E74` | `#78365A` | 5.0:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.905 and `muted` at L 0.850 for every hue; `soft` +0.080 and `strong` -0.090 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension ochre-theme-3.1.0.vsix
```

Then pick **Ochre** or **Ochre Light** from *Preferences: Color Theme*.
