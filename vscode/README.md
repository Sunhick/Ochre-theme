# Ochre for VS Code

Three themes built from old pigments, led by ochre gold: **Ochre**, on dark
green slate for the night; **Ochre Dim**, the same pigments on a deeper
slate for very dark rooms; and **Ochre Light**, on a raw ochre page for the day.

| Role                                                 | Color     | Ochre     | Ochre Dim | Ochre Light |
| ---------------------------------------------------- | --------- | --------- | --------- | ----------- |
| Keywords, tags, headings, cursor, active tab, badges | Ochre     | `#F0B24D` | `#D0983C` | `#603900`   |
| Functions, methods, decorators                       | Verdigris | `#7ABBAE` | `#61A59A` | `#013E3C`   |
| Strings, added lines                                 | Lichen    | `#B5C978` | `#96AD66` | `#334E2F`   |
| Types, classes, namespaces, links                    | Woad      | `#90A3B3` | `#758C9D` | `#274A6B`   |
| Numbers, constants                                   | Madder    | `#D28F9D` | `#BA7F94` | `#6E2E55`   |
| Escapes, regex, macros, search matches               | Sienna    | `#D99937` | `#BE7D22` | `#5E160C`   |
| Errors, deleted lines                                | Cinnabar  | `#ED836A` | `#D5715C` | `#8D1928`   |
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
| `bg-raised` | `#27302A` | 0.298 / 0.016 / 156° | 1.2:1 | Popups, mode line, tooltips |
| `region` | `#313A34` | 0.338 / 0.016 / 156° | 1.4:1 | Selection |
| `border` | `#3A433D` | 0.373 / 0.016 / 156° | 1.6:1 | Borders, dividers, whitespace marks |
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
| `madder` | 0.720 / 0.083 / 6° | `#483236` | `#5B3C43` | `#B27A86` | `#D28F9D` | `#E8ADB9` | 6.3:1 | Numbers, constants, enum members |
| `sienna` | 0.729 / 0.134 / 74° | `#4B3618` | `#5F4113` | `#B88335` | `#D99937` | `#EEB76B` | 6.6:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.721 / 0.136 / 34° | `#4E2B23` | `#643327` | `#C8715C` | `#ED836A` | `#FFA58F` | 6.2:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.080 and `strong` +0.085 from each accent's base lightness.

#### Ochre Dim (dark)

![Ochre Dim palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre-dim.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#09110B` | 0.167 / 0.018 / 152° | 1.1:1 | Window frame, tab strip, status bar, code blocks |
| `bg` | `#111A14` | 0.207 / 0.018 / 155° | 1.0:1 | Editor background |
| `bg-hl` | `#19211B` | 0.238 / 0.016 / 153° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#1D241E` | 0.251 / 0.015 / 149° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#252C26` | 0.284 / 0.015 / 149° | 1.2:1 | Selection |
| `border` | `#2C342E` | 0.315 / 0.015 / 153° | 1.4:1 | Borders, dividers, whitespace marks |
| `guide` | `#3B453E` | 0.379 / 0.018 / 155° | 1.8:1 | Active indent guide, scrollbar thumb |
| `faint` | `#858171` | 0.602 / 0.024 / 95° | 4.5:1 | Line numbers, inlay hints |
| `comment` | `#92876F` | 0.627 / 0.037 / 86° | 5.0:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#A19579` | 0.673 / 0.042 / 88° | 6.0:1 | Docs, operators, punctuation |
| `fg` | `#BBA883` | 0.739 / 0.055 / 84° | 7.7:1 | Body text |
| `fg-bright` | `#CAB792` | 0.786 / 0.054 / 84° | 9.1:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.717 / 0.126 / 76° | `#3A2708` | `#4D3302` | `#C19249` | `#D0983C` | `#E6B56C` | 7.0:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.673 / 0.071 / 183° | `#1A302C` | `#1D403B` | `#629A91` | `#61A59A` | `#85BEB4` | 6.2:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.713 / 0.099 / 124° | `#2C331B` | `#37421F` | `#8FA368` | `#96AD66` | `#B2C78A` | 7.2:1 | Strings, additions |
| `woad` | 0.628 / 0.037 / 240° | `#22292F` | `#2C373F` | `#708391` | `#758C9D` | `#91A6B5` | 5.1:1 | Types, classes, namespaces, links, info |
| `madder` | 0.662 / 0.078 / 356° | `#37232A` | `#4A2D37` | `#AC7A8B` | `#BA7F94` | `#D09CAE` | 5.5:1 | Numbers, constants, enum members |
| `sienna` | 0.643 / 0.128 / 70° | `#3C2609` | `#513000` | `#AE7833` | `#BE7D22` | `#D39A56` | 5.2:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.658 / 0.130 / 33° | `#3D1C15` | `#542319` | `#C36F5D` | `#D5715C` | `#E9917E` | 5.4:1 | Errors, deletions |

Accent steps: `tint` at L 0.290 and `muted` at L 0.342 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.028 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#D7B989` | 0.800 / 0.072 / 79° | 1.2:1 | Window frame, tab strip, status bar, code blocks |
| `bg` | `#E6C99A` | 0.849 / 0.070 / 80° | 1.0:1 | Editor background |
| `bg-hl` | `#DFC191` | 0.825 / 0.072 / 79° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#D9BB8B` | 0.806 / 0.072 / 79° | 1.2:1 | Popups, mode line, tooltips |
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
| `verdigris` | 0.329 / 0.056 / 191° | `#C5CDB9` | `#ABBEAA` | `#164A48` | `#013E3C` | `#002524` | 7.5:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.393 / 0.061 / 141° | `#D1D2B1` | `#BCC29A` | `#405A3C` | `#334E2F` | `#1D361A` | 5.8:1 | Strings, additions |
| `woad` | 0.399 / 0.069 / 249° | `#C7CAC7` | `#AEBAC0` | `#355676` | `#274A6B` | `#113250` | 5.8:1 | Types, classes, namespaces, links, info |
| `madder` | 0.403 / 0.103 / 345° | `#E7BEBC` | `#DEA7AE` | `#7A3C61` | `#6E2E55` | `#51173C` | 6.0:1 | Numbers, constants, enum members |
| `sienna` | 0.322 / 0.106 / 31° | `#ECBEA5` | `#E6A78A` | `#6A261B` | `#5E160C` | `#3E0300` | 8.3:1 | Escapes, regex, macros, search matches, bold |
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
