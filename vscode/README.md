# Ochre for VS Code

Three themes built from old pigments, led by ochre gold: **Ochre**, on dark
green slate for the night; **Ochre Dim**, the same with softer text for very
dark rooms; and **Ochre Light**, on a raw ochre page for the day.

| Role                                                 | Color     | Ochre     | Ochre Dim | Ochre Light |
| ---------------------------------------------------- | --------- | --------- | --------- | ----------- |
| Keywords, tags, headings, cursor, active tab, badges | Ochre     | `#EAB358` | `#D8A246` | `#5D3900`   |
| Functions, methods, decorators                       | Verdigris | `#74BEAD` | `#63AE9D` | `#03413D`   |
| Strings, added lines                                 | Lichen    | `#AAC688` | `#99B578` | `#334E2F`   |
| Types, classes, namespaces, links                    | Woad      | `#90A3B3` | `#8295A5` | `#274A6B`   |
| Numbers, constants                                   | Madder    | `#D58CA6` | `#C57E98` | `#762D52`   |
| Escapes, regex, macros, search matches               | Sienna    | `#DE984E` | `#C58839` | `#5E2117`   |
| Errors, deleted lines                                | Cinnabar  | `#F3847A` | `#E2746B` | `#8D1928`   |
| Comments (italic)                                    | Gray      | `#ADA084` | `#9F9276` | `#55463B`   |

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
| `fg` | `#D4C3A2` | 0.823 / 0.048 / 84° | 9.3:1 | Body text |
| `fg-bright` | `#E4D3B2` | 0.872 / 0.048 / 84° | 11.0:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.800 / 0.125 / 78° | `#49371A` | `#5C4317` | `#C99B51` | `#EAB358` | `#FFD18A` | 8.5:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.748 / 0.078 / 178° | `#28403A` | `#2D4F47` | `#65A294` | `#74BEAD` | `#99D7C8` | 7.5:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.790 / 0.089 / 128° | `#3A432F` | `#455235` | `#93AA77` | `#AAC688` | `#C7E0AB` | 8.6:1 | Strings, additions |
| `woad` | 0.706 / 0.032 / 244° | `#32383D` | `#3D464D` | `#7A8A97` | `#90A3B3` | `#ADBDCB` | 6.2:1 | Types, classes, namespaces, links, info |
| `madder` | 0.721 / 0.094 / 357° | `#493139` | `#5D3A46` | `#B4778C` | `#D58CA6` | `#EBABC1` | 6.2:1 | Numbers, constants, enum members |
| `sienna` | 0.735 / 0.123 / 65° | `#4C351E` | `#613F1C` | `#BC8246` | `#DE984E` | `#F3B67A` | 6.7:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.733 / 0.137 / 26° | `#4F2A26` | `#65312D` | `#CD7269` | `#F3847A` | `#FEAAA1` | 6.4:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.082 and `strong` +0.085 from each accent's base lightness.

#### Ochre Dim (dark)

![Ochre Dim palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre-dim.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#101913` | 0.202 / 0.018 / 155° | 1.1:1 | Window frame, tab strip, status bar, code blocks |
| `bg` | `#1A231D` | 0.245 / 0.017 / 156° | 1.0:1 | Editor background |
| `bg-hl` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#2E3630` | 0.323 / 0.015 / 153° | 1.3:1 | Selection |
| `border` | `#353E38` | 0.353 / 0.016 / 156° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#454F48` | 0.416 / 0.017 / 155° | 1.9:1 | Active indent guide, scrollbar thumb |
| `faint` | `#938870` | 0.630 / 0.037 / 86° | 4.6:1 | Line numbers, inlay hints |
| `comment` | `#9C9076` | 0.657 / 0.040 / 86° | 5.1:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#A79A7D` | 0.690 / 0.043 / 87° | 5.8:1 | Docs, operators, punctuation |
| `fg` | `#C2B291` | 0.769 / 0.049 / 85° | 7.7:1 | Body text |
| `fg-bright` | `#D1C1A0` | 0.816 / 0.048 / 85° | 9.1:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.746 / 0.125 / 78° | `#423114` | `#553C0F` | `#C6994F` | `#D8A246` | `#EEBF75` | 7.0:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.697 / 0.080 / 178° | `#213A34` | `#254941` | `#63A092` | `#63AE9D` | `#88C7B8` | 6.2:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.737 / 0.089 / 128° | `#333C28` | `#3E4B2E` | `#91A875` | `#99B578` | `#B6CF9A` | 7.1:1 | Strings, additions |
| `woad` | 0.660 / 0.032 / 244° | `#2C3237` | `#363F47` | `#7A8A97` | `#8295A5` | `#9EAFBD` | 5.2:1 | Types, classes, namespaces, links, info |
| `madder` | 0.674 / 0.094 / 356° | `#422B33` | `#553440` | `#B3778D` | `#C57E98` | `#DB9CB2` | 5.2:1 | Numbers, constants, enum members |
| `sienna` | 0.674 / 0.120 / 70° | `#443017` | `#573A15` | `#B38041` | `#C58839` | `#DAA566` | 5.3:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.683 / 0.138 / 26° | `#482421` | `#5E2B27` | `#CC7068` | `#E2746B` | `#F6958C` | 5.3:1 | Errors, deletions |

Accent steps: `tint` at L 0.325 and `muted` at L 0.375 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.036 and `strong` +0.085 from each accent's base lightness.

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
| `guide` | `#A6886D` | 0.648 / 0.053 / 64° | 2.1:1 | Active indent guide, scrollbar thumb |
| `faint` | `#625348` | 0.454 / 0.026 / 58° | 4.6:1 | Line numbers, inlay hints |
| `comment` | `#594A3F` | 0.421 / 0.027 / 58° | 5.3:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#4A3C31` | 0.368 / 0.027 / 60° | 6.7:1 | Docs, operators, punctuation |
| `fg` | `#2F2218` | 0.264 / 0.027 / 59° | 9.7:1 | Body text |
| `fg-bright` | `#1C1107` | 0.189 / 0.026 / 63° | 11.6:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.379 / 0.082 / 70° | `#ECB97C` | `#C8AD8E` | `#694617` | `#5D3900` | `#3E2501` | 6.4:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.339 / 0.058 / 188° | `#B7CFCC` | `#9DC0BC` | `#194D49` | `#03413D` | `#012825` | 7.2:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.393 / 0.061 / 141° | `#C6D4C3` | `#B0C4AD` | `#405A3C` | `#334E2F` | `#1D361A` | 5.8:1 | Strings, additions |
| `woad` | 0.399 / 0.069 / 249° | `#BACBDD` | `#A2BBD4` | `#355676` | `#274A6B` | `#113250` | 5.8:1 | Types, classes, namespaces, links, info |
| `madder` | 0.413 / 0.111 / 352° | `#E4BDCD` | `#DDA5BD` | `#823C5E` | `#762D52` | `#59153A` | 5.8:1 | Numbers, constants, enum members |
| `sienna` | 0.338 / 0.092 / 32° | `#E3C0B9` | `#DBAAA0` | `#6A2F25` | `#5E2117` | `#420903` | 7.7:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.421 / 0.150 / 20° | `#ECB3B1` | `#EA9998` | `#992E36` | `#8D1928` | `#690116` | 5.7:1 | Errors, deletions |

Accent steps: `tint` at L 0.836 and `muted` at L 0.781 (shifted for cinnabar -0.018, lichen +0.018, ochre -0.018); `soft` +0.045 and `strong` -0.090 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension ochre-theme-3.1.0.vsix
```

Then pick **Ochre** or **Ochre Light** from *Preferences: Color Theme*.
