# Ochre for VS Code

Two themes built from old pigments, led by ochre gold: **Ochre**, on dark
olive-gray stone for the night, and **Ochre Light**, on a buff page for the
day.

| Role                                                 | Color     | Ochre     | Ochre Light |
| ---------------------------------------------------- | --------- | --------- | ----------- |
| Keywords, tags, headings, cursor, active tab, badges | Ochre     | `#EEBA61` | `#7E5300`   |
| Functions, methods, decorators                       | Verdigris | `#71C3BE` | `#0F6E71`   |
| Strings, added lines                                 | Lichen    | `#B7C792` | `#4D663C`   |
| Types, classes, namespaces, links                    | Woad      | `#8BAAD3` | `#395786`   |
| Numbers, constants                                   | Madder    | `#CF85AA` | `#833354`   |
| Escapes, regex, macros, search matches               | Sienna    | `#DA9F79` | `#753C22`   |
| Errors, deleted lines                                | Cinnabar  | `#EC7364` | `#B3353A`   |
| Comments (italic)                                    | Gray      | `#A8A398` | `#5E5149`   |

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
| `ochre` | 0.818 / 0.122 / 79° | `#48371B` | `#5B4318` | `#C1964D` | `#EEBA61` | `#FFD99C` | 8.2:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.764 / 0.081 / 191° | `#26403E` | `#294F4D` | `#589B97` | `#71C3BE` | `#98DCD7` | 7.1:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.804 / 0.074 / 122° | `#3C4231` | `#495037` | `#93A075` | `#B7C792` | `#D3E2B4` | 8.1:1 | Strings, additions |
| `woad` | 0.730 / 0.069 / 256° | `#313B49` | `#3A495C` | `#6C85A6` | `#8BAAD3` | `#AAC5E9` | 6.1:1 | Types, classes, namespaces, links, info |
| `madder` | 0.704 / 0.102 / 349° | `#4B323E` | `#5E3B4D` | `#A26684` | `#CF85AA` | `#E5A4C3` | 5.3:1 | Numbers, constants, enum members |
| `sienna` | 0.750 / 0.087 / 54° | `#493629` | `#5C412F` | `#AD7D5E` | `#DA9F79` | `#F0BC9B` | 6.4:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.694 / 0.153 / 29° | `#512923` | `#682F28` | `#B9564A` | `#EC7364` | `#FE9688` | 5.0:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 for every hue; `soft` -0.120 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#E4D6C7` | 0.883 / 0.026 / 69° | 1.2:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#F4E6D7` | 0.932 / 0.025 / 69° | 1.0:1 | Editor background |
| `bg-hl` | `#EADCCD` | 0.902 / 0.025 / 69° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#EADCCD` | 0.902 / 0.025 / 69° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#D9CBBC` | 0.849 / 0.026 / 69° | 1.3:1 | Selection, matching paren |
| `border` | `#CCBEAF` | 0.809 / 0.026 / 69° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#B3A49B` | 0.729 / 0.022 / 53° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8D7E75` | 0.604 / 0.023 / 53° | 3.2:1 | Line numbers, inlay hints |
| `comment` | `#695B53` | 0.482 / 0.022 / 52° | 5.3:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#584C44` | 0.426 / 0.021 / 56° | 6.8:1 | Docs, operators, punctuation |
| `fg` | `#382C24` | 0.304 / 0.023 / 55° | 11.0:1 | Body text |
| `fg-bright` | `#231811` | 0.221 / 0.022 / 54° | 14.2:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.478 / 0.101 / 75° | `#EEDDC7` | `#E6C9A2` | `#956B2B` | `#7E5300` | `#5E3D00` | 5.5:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.490 / 0.080 / 198° | `#CBE6E7` | `#AAD8D9` | `#378588` | `#0F6E71` | `#005355` | 4.9:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.479 / 0.071 / 134° | `#DFE9D9` | `#C9DABE` | `#647D54` | `#4D663C` | `#364C25` | 5.2:1 | Strings, additions |
| `woad` | 0.456 / 0.085 / 259° | `#D4E1F4` | `#BACFF0` | `#516E9C` | `#395786` | `#233E69` | 6.0:1 | Types, classes, namespaces, links, info |
| `madder` | 0.443 / 0.116 / 357° | `#F7D5E0` | `#F4BBCE` | `#9B4C6A` | `#833354` | `#651B3C` | 6.7:1 | Numbers, constants, enum members |
| `sienna` | 0.423 / 0.089 / 44° | `#F2DAD0` | `#EDC3B2` | `#8C543B` | `#753C22` | `#58250B` | 7.1:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.519 / 0.162 / 23° | `#FDCCC9` | `#FEB1AD` | `#CB5353` | `#B3353A` | `#911A24` | 4.9:1 | Errors, deletions |

Accent steps: `tint` at L 0.905 and `muted` at L 0.850 for every hue; `soft` +0.080 and `strong` -0.090 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension ochre-theme-3.1.0.vsix
```

Then pick **Ochre** or **Ochre Light** from *Preferences: Color Theme*.
