### Ochre theme

![Earthenware pots of ground pigment on a wooden table: ochres, siennas, umbers, green and blue](assets/pigments.jpg)

<sub>Pigments at the Rembrandt House Museum, Amsterdam. Photo:
["Pigments Rembrandthuis"](https://commons.wikimedia.org/wiki/File:2019-05-09_Pigments_Rembrandthuis.jpg)
by [Rob Oo](https://www.flickr.com/photos/105105658@N03/48157812427/),
[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), cropped and
resized. The photo is not covered by this project's MIT license.</sub>

Three themes for Emacs, VS Code, Ghostty, iTerm2 and Chrome, built from the
pigments of cave walls and old dye pots: ochre, verdigris, lichen, woad,
madder, sienna and cinnabar.

- **Ochre**, pigments on dark green slate, for long sessions at night.
- **Ochre Dim**, the same slate with softer text, for very dark rooms.
- **Ochre Light**, the same pigments on a buff page, for daylight.

#### Ochre

**Emacs**

![Ochre in Emacs](assets/screenshot-ochre-emacs.png)

**VS Code**

![Ochre in VS Code](assets/screenshot-ochre-vscode.png)

**Ghostty**

![Ochre in Ghostty](assets/screenshot-ochre-ghostty.png)

#### Ochre Dim

**Emacs**

![Ochre Dim in Emacs](assets/screenshot-ochre-dim-emacs.png)

**VS Code**

![Ochre Dim in VS Code](assets/screenshot-ochre-dim-vscode.png)

**Ghostty**

![Ochre Dim in Ghostty](assets/screenshot-ochre-dim-ghostty.png)

#### Ochre Light

**Emacs**

![Ochre Light in Emacs](assets/screenshot-ochre-light-emacs.png)

**VS Code**

![Ochre Light in VS Code](assets/screenshot-ochre-light-vscode.png)

**Ghostty**

![Ochre Light in Ghostty](assets/screenshot-ochre-light-ghostty.png)

Screenshots are rendered from each tool's real output by
`tools/screens/render.py`: Emacs's own fontification, VS Code's TextMate
engine with its bundled grammars, and real `git` and `ls` output mapped
through the Ghostty theme.

### Design language

All three themes share one set of rules and differ only in their colors.

**Ochre leads.** Ochre gold is the signature color. It marks the structure
of the code (keywords, tags and headings) and the interface (cursor, active
tab, buttons and badges), so the theme is recognizable at a glance.

**Gold against green-blue.** Functions are verdigris, the green-blue patina
of old copper, the clearest contrast to ochre in the palette. Strings are
pale lichen and types are woad blue. Reds are rare: madder for numbers,
sienna for escapes, and cinnabar only for errors and deletions, so red
always means something.

**One for the night, one for the day.** Nothing is pure black or pure
white. Ochre's editor is a deep green slate (`#1A231D`) rather than near-black, so
the screen never feels like a hole in a dark room. Ochre Light's is an
unbleached buff page (`#F4E1C5`) rather than white, so it doesn't glare. Body
text is 9.3:1 in Ochre and about 11:1 in Ochre Light.

**A dimmer switch.** Ochre Dim is Ochre with its text and accents turned down
by about the same factor on the same slate, so nothing changes meaning. Body
text is 7.7:1. The cost is contrast on highlights, described below, so use
Ochre if you want the most readable of the two.

**Quiet surfaces.** Ochre's surfaces are a dark slate with a muted green tint. Ochre
Light's carry the tint of the page, and so do its text and grays. Window
chrome is the darkest surface, then the sidebar and panels, then the
editor. The current line, popups and selection step from the editor toward
the text color.

**Hue carries meaning.** Each pigment has one job, in every editor:

| Color     | Ochre     | Contrast | Ochre Light | Contrast | Role                                                 |
| --------- | --------- | -------- | ----------- | -------- | ---------------------------------------------------- |
| Text      | `#D4C3A2` | 9.3:1    | `#35281E`   | 11.1:1   | Body text, variables                                 |
| Ochre     | `#EAB358` | 8.5:1    | `#6F4900`   | 6.2:1    | Keywords, tags, headings, cursor, active tab, badges |
| Verdigris | `#74BEAD` | 7.5:1    | `#0B524C`   | 7.1:1    | Functions, methods, decorators                       |
| Lichen    | `#AAC688` | 8.6:1    | `#455C38`   | 5.8:1    | Strings, added lines                                 |
| Woad      | `#90A3B3` | 6.2:1    | `#38597C`   | 5.7:1    | Types, classes, namespaces, links                    |
| Madder    | `#D58CA6` | 6.2:1    | `#7A3054`   | 6.9:1    | Numbers, constants                                   |
| Sienna    | `#DE984E` | 6.7:1    | `#6A2F1F`   | 8.1:1    | Escapes, regex, macros, search matches               |
| Cinnabar  | `#F3847A` | 6.4:1    | `#A02E33`   | 5.6:1    | Errors, deleted lines                                |
| Gray      | `#ADA084` | 6.3:1    | `#645449`   | 5.7:1    | Comments (italic)                                    |
| Dim gray  | `#988C74` | 4.9:1    | `#706156`   | 4.6:1    | Line numbers                                         |

Variables, parameters and properties stay in plain or slightly dimmed
text, and operators use the dimmed text color, so the accents only mark
things worth noticing.

**One accent for attention.** In the interface, ochre marks what is active
and sienna marks search matches, so matches stand apart from the slate
selection. A matching bracket is verdigris and changed lines are ochre.

**One palette, every tool.** Every port reads the same colors, and the 16
terminal colors are identical in Emacs, the VS Code terminal, Ghostty and
iTerm2, and the same kind of code gets the same color in every language.
`tools/check.py` verifies this, and that syntax and interface colors
(selection, search, brackets, change marks, tabs) match between editors.

**Restrained type styles.** Italic is for comments, docs, quotes and
Markdown italics. In code, bold is kept for warnings and errors.

**Low glare, low blue.** Text on dark is capped at 9.6:1 (8:1 in
Ochre Dim), because brighter
text can look like it glows at night. Text and grays are a warm, golden cream rather than white, the light
page is buff rather than white, and the blues lean toward gray. The page
gives off a bit over half the blue of a white one. This helps in the
evening, but it doesn't replace dimming the screen or a system setting such
as Night Shift.

**Accessible by rule.** `tools/check.py` fails the build unless, by WCAG 2
contrast:

- all code, comments and line numbers reach 4.5:1 on the editor background
  (accents 5.5:1), and body text 9:1;
- code and comments also reach 4.5:1 on the current line, selections,
  search matches, bracket matches and diffs in VS Code, and in every Emacs
  face that shows text;
- focus outlines, input borders and the cursor reach 3:1;
- pairs that carry a signal (keywords and errors, functions and types,
  strings and numbers, added and removed lines) stay distinct under
  simulated protanopia, deuteranopia and tritanopia.

Ochre Dim has lower limits: body text 7:1 and accents 5:1 on the editor
background. Its text still reaches 4.5:1 there and on the current line, but
only 4:1 on selections, search matches and diffs, just under the WCAG AA level.

Disabled items, decorative borders and indent guides are exempt, as in WCAG.

### Color palette

<!-- BEGIN GENERATED PALETTE -->
#### Ochre (dark)

![Ochre palette](assets/palette-ochre.png)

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

![Ochre Dim palette](assets/palette-ochre-dim.png)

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

![Ochre Light palette](assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#E5D1B4` | 0.870 / 0.045 / 77° | 1.2:1 | Window frame, tab strip, status bar, code blocks |
| `bg` | `#F4E1C5` | 0.918 / 0.042 / 78° | 1.0:1 | Editor background |
| `bg-hl` | `#EDD9BC` | 0.894 / 0.044 / 77° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#EBD7BA` | 0.888 / 0.044 / 77° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#E6C9A3` | 0.851 / 0.060 / 74° | 1.2:1 | Selection |
| `border` | `#CDB99C` | 0.795 / 0.046 / 77° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#B0A093` | 0.716 / 0.026 / 61° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#706156` | 0.504 / 0.026 / 58° | 4.6:1 | Line numbers, inlay hints |
| `comment` | `#66574C` | 0.468 / 0.026 / 58° | 5.4:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#56483D` | 0.413 / 0.026 / 60° | 6.9:1 | Docs, operators, punctuation |
| `fg` | `#35281E` | 0.289 / 0.026 / 59° | 11.1:1 | Body text |
| `fg-bright` | `#20150B` | 0.207 / 0.026 / 63° | 14.0:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.437 / 0.092 / 75° | `#F4D4AA` | `#DEC3A0` | `#7B561B` | `#6F4900` | `#4F3302` | 6.2:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.397 / 0.066 / 186° | `#D0E5E2` | `#B2D7D2` | `#225E58` | `#0B524C` | `#023833` | 7.1:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.446 / 0.063 / 135° | `#E0E9DA` | `#C9DAC1` | `#526845` | `#455C38` | `#2E4322` | 5.8:1 | Strings, additions |
| `woad` | 0.454 / 0.069 / 251° | `#D4E1F0` | `#BAD0E9` | `#466688` | `#38597C` | `#224060` | 5.7:1 | Types, classes, namespaces, links, info |
| `madder` | 0.425 / 0.111 / 353° | `#F5D6E2` | `#F2BCD2` | `#863F60` | `#7A3054` | `#5C193C` | 6.9:1 | Numbers, constants, enum members |
| `sienna` | 0.383 / 0.089 / 36° | `#F3D9D2` | `#EEC2B6` | `#763D2D` | `#6A2F1F` | `#4E1809` | 8.1:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.477 / 0.150 / 23° | `#FBCDCA` | `#FDB1AD` | `#AC4042` | `#A02E33` | `#7F121D` | 5.6:1 | Errors, deletions |

Accent steps: `tint` at L 0.905 and `muted` at L 0.850 (shifted for cinnabar -0.018, lichen +0.018, ochre -0.018); `soft` +0.045 and `strong` -0.090 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

### Building

Everything is generated from the colors in `tools/variants.py`; the VS Code
themes also use the template in `tools/sources/ochre.json`. The Makefile wraps the build:

| Command               | What it does                                                 |
| --------------------- | ------------------------------------------------------------ |
| `make`                | List the targets                                             |
| `make build`          | Regenerate every port                                        |
| `make check`          | Build, then run the consistency checks                       |
| `make dist`           | Build, check and write every bundle to `dist/`               |
| `make vsix`           | VS Code extension, `dist/ochre-theme-<version>.vsix`         |
| `make chrome`         | Chrome themes and Ochre Pages, `dist/ochre-theme[-dim\|-light\|-pages]-chrome-<version>.zip` |
| `make emacs`          | Byte-compile, then `dist/ochre-theme-emacs-<version>.tar.gz` |
| `make terminals`      | Ghostty themes and iTerm2 presets in `dist/`                 |
| `make screens`        | Re-render the README screenshots                             |
| `make install-vscode` | Build the `.vsix` and install it into VS Code                |
| `make clean`          | Remove `dist/` and build leftovers                           |

The VS Code and screenshot targets need Node. If `npx` or `npm` on your
path is broken, point the Makefile at another one, for example
`make NPX=~/.nvm/versions/node/v22.14.0/bin/npx vsix`. Screenshots also
need Emacs.app, Visual Studio Code.app and Google Chrome.app.

### Releases

GitHub Actions builds every push and pull request (`.github/workflows/ci.yml`):
it runs `make check`, fails if the generated files are out of date, and
attaches the `make dist` bundles to the run.

To publish a release, bump `"version"` in `vscode/package.json`, run
`make build`, commit, then push a matching tag:

```sh
git tag v3.0.1
git push origin v3.0.1
```

`.github/workflows/release.yml` checks that the tag matches the version,
runs `make dist`, and creates a GitHub Release with the `.vsix`, the Chrome
`.zip`, the Emacs `.tar.gz`, and the Ghostty and iTerm2 themes attached.

It can also publish the `.vsix` to the VS Code Marketplace without a stored
token. To turn that on:

1. Upload the first version by hand on the
   [publisher page](https://marketplace.visualstudio.com/manage).
2. There, under **Trusted Publishing**, add a policy for owner `Sunhick`,
   repository `Ochre-theme` and workflow `release.yml`.
3. In the GitHub repository's settings, add an Actions variable
   `PUBLISH_MARKETPLACE` set to `true`.

### Layout

| Path                            | What                                                     |
| ------------------------------- | -------------------------------------------------------- |
| `Makefile`                      | Build, check and bundle targets                          |
| `tools/sources/ochre.json`      | VS Code theme template, written against role names       |
| `tools/variants.py`             | The colors of all three themes                           |
| `tools/palette.py`              | Palette roles and terminal colors                        |
| `tools/colorspace.py`           | OKLCH to sRGB, WCAG contrast, color-blindness simulation |
| `tools/emacs.py`                | Writes `emacs/ochre*-theme.el`                           |
| `tools/vscode.py`               | Fills the VS Code template                               |
| `tools/terminals.py`            | Ghostty theme and iTerm2 color preset                    |
| `tools/chrome.py`               | Chrome theme extension                                   |
| `tools/pages.py`                | Manifest and colors for `chrome/Ochre Pages/`            |
| `tools/swatches.py`             | Palette image in `assets/`                               |
| `tools/docs.py`                 | Palette tables in the READMEs                            |
| `tools/build.py`                | Runs all of the above                                    |
| `tools/check.py`                | Cross-port consistency checks                            |
| `tools/screens/`                | Renders the README screenshots                           |
| `emacs/ochre-theme-common.el`   | Emacs faces, written against role names                  |
| `emacs/ochre*-theme.el`         | Generated: palette + `ochre-theme-common-apply`          |
| `vscode/`                       | VS Code extension; `themes/` is generated                |
| `ghostty/`, `iterm/`, `chrome/` | Terminal and browser themes; generated                   |
| `chrome/Ochre Pages/*.js`       | Dark page extension; written by hand except `palette.js` |

To change a color, edit `tools/variants.py`, then run `make check`. To
change which color something in VS Code uses, edit
`tools/sources/ochre.json`.

### Emacs

Needs Emacs 27.1 or later. On Emacs 30 or later, install it from GitHub:

```elisp
(use-package ochre-theme
  :vc (:url "https://github.com/Sunhick/Ochre-theme" :lisp-dir "emacs" :rev :newest)
  :config (load-theme 'ochre t))
```

Or clone the repository and add its `emacs` directory:

```elisp
(add-to-list 'custom-theme-load-path "/path/to/Ochre-theme/emacs")
(load-theme 'ochre t)        ; or 'ochre-dim, 'ochre-light
```

Supports built-in faces, tree-sitter font-lock (Emacs 29+), Emacs Lisp
(shorthands, edebug, eros, highlight-quoted, highlight-defined,
highlight-numbers, lisp-extra-font-lock, paren-face), conf-mode and dotenv
files, git-commit and git-rebase (magit), nxml, web-mode, css-mode, tab
bar, line numbers, isearch, show-paren, diff, diff-hl, dired, whitespace,
org, markdown, magit, company, corfu, vertico, orderless, marginalia,
consult, flycheck, flymake, eglot, lsp-mode, which-key, rainbow-delimiters
and ANSI colors.

### VS Code

```sh
make install-vscode
```

Then pick **Ochre**, **Ochre Dim** or **Ochre Light** under *Preferences: Color Theme*. To
follow the system's light and dark mode, add this to `settings.json`:

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Ochre",
"workbench.preferredLightColorTheme": "Ochre Light"
```

See
[vscode/README.md](vscode/README.md).

### Ghostty

```sh
mkdir -p ~/.config/ghostty/themes
cp ghostty/* ~/.config/ghostty/themes/
echo 'theme = light:Ochre Light,dark:Ochre' >> ~/.config/ghostty/config
```

This follows the system appearance; use `theme = Ochre` to stay dark,
or `Ochre Dim` for softer text.
Reload the config with `cmd+shift+,`.

### iTerm2

Run `open iterm/*.itermcolors`, or use *Settings → Profiles → Colors →
Color Presets… → Import…*, then pick a theme from the same menu.

### Chrome

1. Open `chrome://extensions` and turn on **Developer mode**.
2. Click **Load unpacked** and choose the `chrome/Ochre`,
   `chrome/Ochre Dim` or `chrome/Ochre Light` folder.

The window frame and tab strip use the darkest surface, the active tab and
toolbar match the editor background, and the address bar is a raised
input. To go back to the default look, open `chrome://settings/appearance`
and click **Reset to default**.

#### Dark web pages

A Chrome theme can't change web pages, so sites with a dark mode stay black.
**Ochre Pages** is a separate extension that paints their near-black
backgrounds with Ochre's slate. Load the `chrome/Ochre Pages` folder the same
way as a theme; the two work together.

- Light pages, text, images, buttons and colored areas are left alone.
- With Chrome's Auto Dark Mode on (`chrome://flags/#enable-force-dark`), light
  sites get the slate too, instead of Chrome's `#121212`.
- If a site looks wrong, click the extension's icon to turn it off for that
  site. Click again to turn it back on.
- Chrome asks for access to all sites because the extension has to restyle
  them. It makes no network requests, and the list of sites you turn off stays
  in your browser profile.
- The slate is lighter than black, so gray text on those sites loses some
  contrast.
- Chrome doesn't let extensions change its own pages or the Web Store.
