# Ochre for VS Code

Three themes built from old pigments, led by ochre gold: **Ochre**, on dark
green slate for the night; **Ochre Dim**, the same pigments on a deeper
slate for very dark rooms; and **Ochre Light**, on a raw ochre page for the day.

| Role                                                 | Color     | Ochre     | Ochre Dim | Ochre Light |
| ---------------------------------------------------- | --------- | --------- | --------- | ----------- |
| Keywords, tags, headings, cursor, active tab, badges | Ochre     | `#F0B24D` | `#D0983C` | `#603900`   |
| Functions, methods, decorators                       | Verdigris | `#7ABBAE` | `#65A396` | `#03413D`   |
| Strings, added lines                                 | Lichen    | `#B5C978` | `#96AD66` | `#334E2F`   |
| Types, classes, namespaces, links                    | Woad      | `#90A3B3` | `#7A8C9A` | `#274A6B`   |
| Numbers, constants                                   | Madder    | `#D18F9C` | `#B57889` | `#762D52`   |
| Escapes, regex, macros, search matches               | Sienna    | `#DA9A3B` | `#BA7C30` | `#5E2117`   |
| Errors, deleted lines                                | Cinnabar  | `#EA856A` | `#D27561` | `#8D1928`   |
| Comments (italic)                                    | Gray      | `#ADA084` | `#95896F` | `#51453A`   |

## Follow the system appearance

To switch between dark and light with your system's light and dark mode, add this
to `settings.json`:

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Ochre",
"workbench.preferredLightColorTheme": "Ochre Light"
```

## Palette

<!-- BEGIN GENERATED PALETTE -->
#### Ochre (dark)

![Ochre palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#101913` | 0.202 / 0.018 / 155° | 1.1:1 | Window frame, tab strip, status bar, code blocks |
| `bg` | `#1A231D` | 0.245 / 0.017 / 156° | 1.0:1 | Editor background |
| `bg-hl` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#313A34` | 0.338 / 0.016 / 156° | 1.4:1 | Selection |
| `border` | `#353E38` | 0.353 / 0.016 / 156° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#454F48` | 0.416 / 0.017 / 155° | 1.9:1 | Active indent guide, scrollbar thumb |
| `faint` | `#988C74` | 0.644 / 0.037 / 85° | 4.9:1 | Line numbers, inlay hints |
| `comment` | `#A6997F` | 0.687 / 0.040 / 85° | 5.7:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#B7A98C` | 0.739 / 0.043 / 85° | 7.0:1 | Docs, operators, punctuation |
| `fg` | `#DBC193` | 0.822 / 0.068 / 82° | 9.3:1 | Body text |
| `fg-bright` | `#EBD1A3` | 0.871 / 0.067 / 82° | 10.9:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.803 / 0.136 / 77° | `#4B3616` | `#5E4210` | `#CF9B49` | `#F0B24D` | `#FED291` | 8.6:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.744 / 0.069 / 180° | `#2B3F3B` | `#304F49` | `#6AA095` | `#7ABBAE` | `#9ED4C8` | 7.3:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.802 / 0.108 / 120° | `#3C4329` | `#48512B` | `#9DAE6C` | `#B5C978` | `#D2E39E` | 8.9:1 | Strings, additions |
| `woad` | 0.706 / 0.032 / 244° | `#32383D` | `#3D464D` | `#7B8A97` | `#90A3B3` | `#ADBDCB` | 6.2:1 | Types, classes, namespaces, links, info |
| `madder` | 0.719 / 0.082 / 6° | `#483236` | `#5B3C42` | `#B17A85` | `#D18F9C` | `#E7ADB8` | 6.2:1 | Numbers, constants, enum members |
| `sienna` | 0.732 / 0.132 / 73° | `#4B3619` | `#5F4114` | `#B98438` | `#DA9A3B` | `#EFB86D` | 6.7:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.720 / 0.130 / 36° | `#4D2C23` | `#633427` | `#C6725C` | `#EA856A` | `#FEA58D` | 6.2:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.080 and `strong` +0.085 from each accent's base lightness.

#### Ochre Dim (dark)

![Ochre Dim palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre-dim.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#09110B` | 0.167 / 0.018 / 152° | 1.1:1 | Window frame, tab strip, status bar, code blocks |
| `bg` | `#111A14` | 0.207 / 0.018 / 155° | 1.0:1 | Editor background |
| `bg-hl` | `#19211B` | 0.238 / 0.016 / 153° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#19211B` | 0.238 / 0.016 / 153° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#252C26` | 0.284 / 0.015 / 149° | 1.2:1 | Selection |
| `border` | `#2C342E` | 0.315 / 0.015 / 153° | 1.4:1 | Borders, dividers, whitespace marks |
| `guide` | `#3B453E` | 0.379 / 0.018 / 155° | 1.8:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8B8069` | 0.603 / 0.036 / 85° | 4.6:1 | Line numbers, inlay hints |
| `comment` | `#92876F` | 0.627 / 0.037 / 86° | 5.0:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#9D9176` | 0.660 / 0.041 / 87° | 5.7:1 | Docs, operators, punctuation |
| `fg` | `#BBA883` | 0.739 / 0.055 / 84° | 7.7:1 | Body text |
| `fg-bright` | `#CAB792` | 0.786 / 0.054 / 84° | 9.1:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.717 / 0.126 / 76° | `#3A2708` | `#4D3302` | `#C19249` | `#D0983C` | `#E6B56C` | 7.0:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.669 / 0.067 / 179° | `#1B302C` | `#203F39` | `#65988D` | `#65A396` | `#88BCB0` | 6.1:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.713 / 0.099 / 124° | `#2C331B` | `#37421F` | `#8FA368` | `#96AD66` | `#B2C78A` | 7.2:1 | Strings, additions |
| `woad` | 0.631 / 0.030 / 241° | `#23292E` | `#2E373E` | `#74838F` | `#7A8C9A` | `#96A6B2` | 5.1:1 | Types, classes, namespaces, links, info |
| `madder` | 0.641 / 0.079 / 1° | `#382329` | `#4B2D35` | `#A77381` | `#B57889` | `#CB95A3` | 5.1:1 | Numbers, constants, enum members |
| `sienna` | 0.637 / 0.118 / 68° | `#3C260D` | `#4F3109` | `#AA773B` | `#BA7C30` | `#CF995D` | 5.1:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.662 / 0.121 / 33° | `#3C1D16` | `#52251B` | `#C07261` | `#D27561` | `#E69583` | 5.5:1 | Errors, deletions |

Accent steps: `tint` at L 0.290 and `muted` at L 0.342 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.028 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#D7B989` | 0.800 / 0.072 / 79° | 1.2:1 | Window frame, tab strip, status bar, code blocks |
| `bg` | `#E6C99A` | 0.849 / 0.070 / 80° | 1.0:1 | Editor background |
| `bg-hl` | `#DFC191` | 0.825 / 0.072 / 79° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#DDBF8F` | 0.819 / 0.072 / 79° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#D8B178` | 0.782 / 0.087 / 76° | 1.3:1 | Selection |
| `border` | `#BFA272` | 0.727 / 0.073 / 80° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#A48A65` | 0.648 / 0.060 / 76° | 2.1:1 | Active indent guide, scrollbar thumb |
| `faint` | `#5E5548` | 0.454 / 0.024 / 77° | 4.6:1 | Line numbers, inlay hints |
| `comment` | `#554A3E` | 0.417 / 0.024 / 70° | 5.4:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#433C33` | 0.360 / 0.018 / 74° | 6.8:1 | Docs, operators, punctuation |
| `fg` | `#2D2316` | 0.264 / 0.027 / 73° | 9.7:1 | Body text |
| `fg-bright` | `#1A1206` | 0.189 / 0.026 / 77° | 11.6:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.383 / 0.084 / 68° | `#E6BB83` | `#DAA766` | `#6C4617` | `#603900` | `#412500` | 6.3:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.339 / 0.058 / 188° | `#C5CDB8` | `#ABBEA8` | `#194D49` | `#03413D` | `#012825` | 7.2:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.393 / 0.061 / 141° | `#D1D2B1` | `#BCC29A` | `#405A3C` | `#334E2F` | `#1D361A` | 5.8:1 | Strings, additions |
| `woad` | 0.399 / 0.069 / 249° | `#C7CAC7` | `#AEBAC0` | `#355676` | `#274A6B` | `#113250` | 5.8:1 | Types, classes, namespaces, links, info |
| `madder` | 0.413 / 0.111 / 352° | `#EABDB9` | `#E2A5AA` | `#823C5E` | `#762D52` | `#59153A` | 5.8:1 | Numbers, constants, enum members |
| `sienna` | 0.338 / 0.092 / 32° | `#E9BFA6` | `#E1A98E` | `#6A2F25` | `#5E2117` | `#420903` | 7.7:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.421 / 0.150 / 20° | `#F0B39F` | `#EE9986` | `#992E36` | `#8D1928` | `#690116` | 5.7:1 | Errors, deletions |

Accent steps: `tint` at L 0.836 and `muted` at L 0.781 (shifted for cinnabar -0.018, lichen +0.018, ochre -0.018); `soft` +0.045 and `strong` -0.090 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension ochre-theme-3.1.0.vsix
```

Then pick **Ochre** or **Ochre Light** from *Preferences: Color Theme*.
