# Ochre for VS Code

Three themes built from old pigments, led by ochre gold: **Ochre**, on dark
green slate for the night; **Ochre Dim**, the same with softer text for very
dark rooms; and **Ochre Light**, on a buff page for the day.

| Role                                                 | Color     | Ochre     | Ochre Dim | Ochre Light |
| ---------------------------------------------------- | --------- | --------- | --------- | ----------- |
| Keywords, tags, headings, cursor, active tab, badges | Ochre     | `#EAB358` | `#D8A246` | `#6F4900`   |
| Functions, methods, decorators                       | Verdigris | `#74BEAD` | `#63AE9D` | `#0B524C`   |
| Strings, added lines                                 | Lichen    | `#AAC688` | `#99B578` | `#455C38`   |
| Types, classes, namespaces, links                    | Woad      | `#90A3B3` | `#8295A5` | `#38597C`   |
| Numbers, constants                                   | Madder    | `#D58CA6` | `#C57E98` | `#7A3054`   |
| Escapes, regex, macros, search matches               | Sienna    | `#D79B71` | `#C68C62` | `#693118`   |
| Errors, deleted lines                                | Cinnabar  | `#F3847A` | `#E2746B` | `#A02E33`   |
| Comments (italic)                                    | Gray      | `#B2A488` | `#A29579` | `#5D4E43`   |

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
| `bg-deep` | `#101913` | 0.202 / 0.018 / 155° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#1A231D` | 0.245 / 0.017 / 156° | 1.0:1 | Editor background |
| `bg-hl` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#2C342E` | 0.315 / 0.015 / 153° | 1.3:1 | Selection, matching paren |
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
| `sienna` | 0.738 / 0.092 / 56° | `#493628` | `#5D402C` | `#B68562` | `#D79B71` | `#EDB894` | 6.8:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.733 / 0.137 / 26° | `#4F2A26` | `#65312D` | `#CD7269` | `#F3847A` | `#FEAAA1` | 6.4:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.082 and `strong` +0.085 from each accent's base lightness.

#### Ochre Dim (dark)

![Ochre Dim palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre-dim.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#101913` | 0.202 / 0.018 / 155° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#1A231D` | 0.245 / 0.017 / 156° | 1.0:1 | Editor background |
| `bg-hl` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#2C342E` | 0.315 / 0.015 / 153° | 1.3:1 | Selection, matching paren |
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
| `sienna` | 0.688 / 0.091 / 56° | `#432F21` | `#553A26` | `#B48461` | `#C68C62` | `#DCA985` | 5.6:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.683 / 0.138 / 26° | `#482421` | `#5E2B27` | `#CC7068` | `#E2746B` | `#F6958C` | 5.3:1 | Errors, deletions |

Accent steps: `tint` at L 0.325 and `muted` at L 0.375 (shifted for cinnabar -0.018, lichen +0.018, woad -0.012, madder -0.006); `soft` -0.036 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](https://raw.githubusercontent.com/Sunhick/Ochre-theme/master/assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#E5D1B4` | 0.870 / 0.045 / 77° | 1.2:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#F4E1C5` | 0.918 / 0.042 / 78° | 1.0:1 | Editor background |
| `bg-hl` | `#EBD7BA` | 0.888 / 0.044 / 77° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#EBD7BA` | 0.888 / 0.044 / 77° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#DFCBAE` | 0.851 / 0.045 / 77° | 1.2:1 | Selection, matching paren |
| `border` | `#CDB99C` | 0.795 / 0.046 / 77° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#B0A093` | 0.716 / 0.026 / 61° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#706156` | 0.504 / 0.026 / 58° | 4.6:1 | Line numbers, inlay hints |
| `comment` | `#66574C` | 0.468 / 0.026 / 58° | 5.4:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#56483D` | 0.413 / 0.026 / 60° | 6.9:1 | Docs, operators, punctuation |
| `fg` | `#35281E` | 0.289 / 0.026 / 59° | 11.1:1 | Body text |
| `fg-bright` | `#20150B` | 0.207 / 0.026 / 63° | 14.0:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.437 / 0.092 / 75° | `#EDDDC8` | `#E4C9A6` | `#7B561B` | `#6F4900` | `#4F3302` | 6.2:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.397 / 0.066 / 186° | `#D0E5E2` | `#B2D7D2` | `#225E58` | `#0B524C` | `#023833` | 7.1:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.446 / 0.063 / 135° | `#E0E9DA` | `#C9DAC1` | `#526845` | `#455C38` | `#2E4322` | 5.8:1 | Strings, additions |
| `woad` | 0.454 / 0.069 / 251° | `#D4E1F0` | `#BAD0E9` | `#466688` | `#38597C` | `#224060` | 5.7:1 | Types, classes, namespaces, links, info |
| `madder` | 0.425 / 0.111 / 353° | `#F5D6E2` | `#F2BCD2` | `#863F60` | `#7A3054` | `#5C193C` | 6.9:1 | Numbers, constants, enum members |
| `sienna` | 0.383 / 0.088 / 43° | `#F2DAD0` | `#EDC3B2` | `#753F28` | `#693118` | `#4D1A02` | 8.0:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.477 / 0.150 / 23° | `#FBCDCA` | `#FDB1AD` | `#AC4042` | `#A02E33` | `#7F121D` | 5.6:1 | Errors, deletions |

Accent steps: `tint` at L 0.905 and `muted` at L 0.850 (shifted for cinnabar -0.018, lichen +0.018); `soft` +0.045 and `strong` -0.090 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension ochre-theme-3.1.0.vsix
```

Then pick **Ochre** or **Ochre Light** from *Preferences: Color Theme*.
