# Ochre for VS Code

Two themes built from old pigments, led by ochre gold: **Ochre**, on dark
green slate for the night, and **Ochre Light**, on a buff page for the
day.

| Role                                                 | Color     | Ochre     | Ochre Light |
| ---------------------------------------------------- | --------- | --------- | ----------- |
| Keywords, tags, headings, cursor, active tab, badges | Ochre     | `#EDB960` | `#6F4900`   |
| Functions, methods, decorators                       | Verdigris | `#77C3B7` | `#0B524C`   |
| Strings, added lines                                 | Lichen    | `#B8C88F` | `#455C38`   |
| Types, classes, namespaces, links                    | Woad      | `#8FA7BC` | `#38597C`   |
| Numbers, constants                                   | Madder    | `#D990AC` | `#7A3054`   |
| Escapes, regex, macros, search matches               | Sienna    | `#DCA077` | `#693118`   |
| Errors, deleted lines                                | Cinnabar  | `#F2857A` | `#A02E33`   |
| Comments (italic)                                    | Gray      | `#ADA490` | `#5D4E43`   |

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
| `bg-deep` | `#101913` | 0.202 / 0.018 / 155° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#1A231D` | 0.245 / 0.017 / 156° | 1.0:1 | Editor background |
| `bg-hl` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#222A24` | 0.275 / 0.016 / 153° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#2C342E` | 0.315 / 0.015 / 153° | 1.3:1 | Selection, matching paren |
| `border` | `#353E38` | 0.353 / 0.016 / 156° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#454F48` | 0.416 / 0.017 / 155° | 1.9:1 | Active indent guide, scrollbar thumb |
| `faint` | `#958C79` | 0.643 / 0.029 / 86° | 4.8:1 | Line numbers, inlay hints |
| `comment` | `#A29985` | 0.685 / 0.030 / 87° | 5.7:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#B3A992` | 0.737 / 0.034 / 87° | 6.9:1 | Docs, operators, punctuation |
| `fg` | `#E9DEC6` | 0.903 / 0.034 / 86° | 12.1:1 | Body text |
| `fg-bright` | `#F7ECD4` | 0.945 / 0.034 / 86° | 13.8:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.815 / 0.122 / 79° | `#48371B` | `#5B4318` | `#C0954C` | `#EDB960` | `#FED89A` | 9.0:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.764 / 0.078 / 183° | `#28403C` | `#2C4F49` | `#5D9B91` | `#77C3B7` | `#9DDCD1` | 7.9:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.806 / 0.078 / 121° | `#3D422F` | `#495035` | `#94A172` | `#B8C88F` | `#D4E3B2` | 9.0:1 | Strings, additions |
| `woad` | 0.717 / 0.041 / 245° | `#333C43` | `#3E4953` | `#6F8293` | `#8FA7BC` | `#ADC1D3` | 6.5:1 | Types, classes, namespaces, links, info |
| `madder` | 0.735 / 0.095 / 355° | `#4B323B` | `#5E3C49` | `#AB7087` | `#D990AC` | `#EFAFC7` | 6.6:1 | Numbers, constants, enum members |
| `sienna` | 0.754 / 0.090 / 55° | `#493629` | `#5D402D` | `#AF7E5D` | `#DCA077` | `#F2BD9A` | 7.2:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.734 / 0.135 / 27° | `#4E2A26` | `#65322D` | `#C0675E` | `#F2857A` | `#FFAAA0` | 6.5:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 for every hue; `soft` -0.120 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#E5D1B4` | 0.870 / 0.045 / 77° | 1.2:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#F4E1C5` | 0.918 / 0.042 / 78° | 1.0:1 | Editor background |
| `bg-hl` | `#EBD7BA` | 0.888 / 0.044 / 77° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#EBD7BA` | 0.888 / 0.044 / 77° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#DAC6A9` | 0.836 / 0.045 / 77° | 1.3:1 | Selection, matching paren |
| `border` | `#CDB99C` | 0.795 / 0.046 / 77° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#B0A093` | 0.716 / 0.026 / 61° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#706156` | 0.504 / 0.026 / 58° | 4.6:1 | Line numbers, inlay hints |
| `comment` | `#66574C` | 0.468 / 0.026 / 58° | 5.4:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#56483D` | 0.413 / 0.026 / 60° | 6.9:1 | Docs, operators, punctuation |
| `fg` | `#35281E` | 0.289 / 0.026 / 59° | 11.1:1 | Body text |
| `fg-bright` | `#20150B` | 0.207 / 0.026 / 63° | 14.0:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.437 / 0.092 / 75° | `#EDDDC8` | `#E4C9A6` | `#866027` | `#6F4900` | `#4F3302` | 6.2:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.397 / 0.066 / 186° | `#D0E5E2` | `#B2D7D2` | `#2D6862` | `#0B524C` | `#023833` | 7.1:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.446 / 0.063 / 135° | `#E0E9DA` | `#C9DAC1` | `#5C7350` | `#455C38` | `#2E4322` | 5.8:1 | Strings, additions |
| `woad` | 0.454 / 0.069 / 251° | `#D4E1F0` | `#BAD0E9` | `#507092` | `#38597C` | `#224060` | 5.7:1 | Types, classes, namespaces, links, info |
| `madder` | 0.425 / 0.111 / 353° | `#F5D6E2` | `#F2BCD2` | `#91496A` | `#7A3054` | `#5C193C` | 6.9:1 | Numbers, constants, enum members |
| `sienna` | 0.383 / 0.088 / 43° | `#F2DAD0` | `#EDC3B2` | `#804831` | `#693118` | `#4D1A02` | 8.0:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.477 / 0.150 / 23° | `#FBCDCA` | `#FDB1AD` | `#B84B4C` | `#A02E33` | `#7F121D` | 5.6:1 | Errors, deletions |

Accent steps: `tint` at L 0.905 and `muted` at L 0.850 for every hue; `soft` +0.080 and `strong` -0.090 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension ochre-theme-3.1.0.vsix
```

Then pick **Ochre** or **Ochre Light** from *Preferences: Color Theme*.
