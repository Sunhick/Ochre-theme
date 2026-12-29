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
- **Ochre Dim**, the same pigments on a deeper slate, for very dark rooms.
- **Ochre Light**, the same pigments on a raw ochre page, for daylight.

Colors chosen by Sunil. Code written with
[Claude Code](https://claude.com/claude-code).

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
the screen never feels like a hole in a dark room. Ochre Light's is a
raw ochre page (`#E6C99A`) rather than white, so it doesn't glare. Body
text is 9.3:1 in Ochre and 9.7:1 in Ochre Light.

**A dimmer switch.** Ochre Dim is Ochre in lower light: the slate is deeper
(`#111A14`), and each pigment keeps its hue but is darker and a little less
saturated, so nothing changes meaning. Body text is 7.7:1. The cost is
contrast on highlights, described below, so use Ochre if you want the most
readable of the two.

**Quiet surfaces.** Ochre's surfaces are a dark slate with a muted green tint. Ochre
Light's carry the tint of the page, and so do its text and grays. Window
chrome is the darkest surface, then the sidebar and panels, then the
editor. The current line, popups and selection step from the editor toward
the text color.

**Hue carries meaning.** Each pigment has one job, in every editor:

| Color     | Ochre     | Contrast | Ochre Light | Contrast | Role                                                 |
| --------- | --------- | -------- | ----------- | -------- | ---------------------------------------------------- |
| Text      | `#DBC193` | 9.3:1    | `#2D2316`   | 9.7:1    | Body text, variables                                 |
| Ochre     | `#F0B24D` | 8.6:1    | `#603900`   | 6.3:1    | Keywords, tags, headings, cursor, active tab, badges |
| Verdigris | `#7ABBAE` | 7.3:1    | `#013E3C`   | 7.5:1    | Functions, methods, decorators                       |
| Lichen    | `#B5C978` | 8.9:1    | `#334E2F`   | 5.8:1    | Strings, added lines                                 |
| Woad      | `#90A3B3` | 6.2:1    | `#274A6B`   | 5.8:1    | Types, classes, namespaces, links                    |
| Madder    | `#D28F9D` | 6.3:1    | `#6E2E55`   | 6.0:1    | Numbers, constants                                   |
| Sienna    | `#D99937` | 6.6:1    | `#5E160C`   | 8.3:1    | Escapes, regex, macros, search matches               |
| Cinnabar  | `#ED836A` | 6.2:1    | `#8D1928`   | 5.7:1    | Errors, deleted lines                                |
| Gray      | `#ADA084` | 6.3:1    | `#51453A`   | 5.8:1    | Comments (italic)                                    |
| Dim gray  | `#988C74` | 4.9:1    | `#5E5548`   | 4.6:1    | Line numbers                                         |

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
page is raw ochre rather than white, and the blues lean toward gray. The page
gives off about a third of the blue of a white one. This helps in the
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

![Ochre Dim palette](assets/palette-ochre-dim.png)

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

![Ochre Light palette](assets/palette-ochre-light.png)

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

#### MELPA

MELPA builds the Emacs package from this repository, so it needs no token.
To submit it, copy `tools/melpa/ochre-theme` to `recipes/ochre-theme` in a
fork of [melpa/melpa](https://github.com/melpa/melpa), test it there with
`make recipes/ochre-theme`, and open a pull request. Once it is merged, MELPA
follows pushes to the default branch and MELPA Stable follows the version tags.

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
| `tools/melpa/ochre-theme`       | MELPA recipe, to copy into a fork of melpa/melpa         |
| `tools/screens/`                | Renders the README screenshots                           |
| `emacs/ochre-theme-common.el`   | Emacs faces, written against role names                  |
| `emacs/ochre*-theme.el`         | Generated: palette + `ochre-theme-common-apply`          |
| `vscode/`                       | VS Code extension; `themes/` is generated                |
| `ghostty/`, `iterm/`, `chrome/` | Terminal and browser themes; generated                   |
| `chrome/Ochre Pages/*.js`       | Web page extension; written by hand except `palette.js`  |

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
or `Ochre Dim` for a darker theme.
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

#### Web pages

A Chrome theme can't change web pages. **Ochre Pages** is a separate extension
that works with Chrome's Auto Dark Mode
(`chrome://flags/#enable-force-dark`): the light sites Chrome darkens get
Ochre's slate instead of `#121212`. Load the `chrome/Ochre Pages` folder the
same way as a theme; the two work together.

- Sites that are already dark keep their own colors.
- Without Auto Dark Mode it changes nothing.
- Text, images, buttons and colored areas are left alone.
- If a site looks wrong, click the extension's icon to turn it off for that
  site. Click again to turn it back on.
- Chrome asks for access to all sites because the extension has to restyle
  them. It makes no network requests, and the list of sites you turn off stays
  in your browser profile.
- The slate is lighter than `#121212`, so gray text on those sites loses some
  contrast.
- Chrome doesn't let extensions change its own pages or the Web Store.
