### Ochre theme

![Earthenware pots of ground pigment on a wooden table: ochres, siennas, umbers, green and blue](assets/pigments.jpg)

<sub>Pigments at the Rembrandt House Museum, Amsterdam. Photo:
["Pigments Rembrandthuis"](https://commons.wikimedia.org/wiki/File:2019-05-09_Pigments_Rembrandthuis.jpg)
by [Rob Oo](https://www.flickr.com/photos/105105658@N03/48157812427/),
[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), cropped and
resized. The photo is not covered by this project's MIT license.</sub>

Two themes for Emacs, VS Code, Ghostty, iTerm2 and Chrome, built from the
pigments of cave walls and old dye pots: ochre, verdigris, lichen, woad,
madder, sienna and cinnabar.

- **Ochre**, pigments on dark green slate, for long sessions at night.
- **Ochre Light**, the same pigments on a buff page, for daylight.

#### Ochre

**Emacs**

![Ochre in Emacs](assets/screenshot-ochre-emacs.png)

**VS Code**

![Ochre in VS Code](assets/screenshot-ochre-vscode.png)

**Ghostty**

![Ochre in Ghostty](assets/screenshot-ochre-ghostty.png)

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

Both themes share one set of rules and differ only in their colors.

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
text is 10.5:1 in Ochre and about 11:1 in Ochre Light.

**Quiet surfaces.** Ochre's surfaces are a dark slate with a muted green tint. Ochre
Light's carry the tint of the page, and so do its text and grays. Window
chrome is the darkest surface, then the sidebar and panels, then the
editor. The current line, popups and selection step from the editor toward
the text color.

**Hue carries meaning.** Each pigment has one job, in every editor:

| Color     | Ochre     | Contrast | Ochre Light | Contrast | Role                                                 |
| --------- | --------- | -------- | ----------- | -------- | ---------------------------------------------------- |
| Text      | `#DBD0B9` | 10.5:1   | `#35281E`   | 11.1:1   | Body text, variables                                 |
| Ochre     | `#EDB960` | 9.0:1    | `#6F4900`   | 6.2:1    | Keywords, tags, headings, cursor, active tab, badges |
| Verdigris | `#77C3B7` | 7.9:1    | `#0B524C`   | 7.1:1    | Functions, methods, decorators                       |
| Lichen    | `#B8C88F` | 9.0:1    | `#455C38`   | 5.8:1    | Strings, added lines                                 |
| Woad      | `#8FA7BC` | 6.5:1    | `#38597C`   | 5.7:1    | Types, classes, namespaces, links                    |
| Madder    | `#D990AC` | 6.6:1    | `#7A3054`   | 6.9:1    | Numbers, constants                                   |
| Sienna    | `#DCA077` | 7.2:1    | `#693118`   | 8.0:1    | Escapes, regex, macros, search matches               |
| Cinnabar  | `#F2857A` | 6.5:1    | `#A02E33`   | 5.6:1    | Errors, deleted lines                                |
| Gray      | `#ADA490` | 6.5:1    | `#5D4E43`   | 6.2:1    | Comments (italic)                                    |
| Dim gray  | `#958C79` | 4.8:1    | `#706156`   | 4.6:1    | Line numbers                                         |

Variables, parameters and properties stay in plain or slightly dimmed
text, and operators use the dimmed text color, so the accents only mark
things worth noticing.

**One accent for attention.** In the interface, ochre marks what is active
and sienna marks search matches, so matches stand apart from selection.

**One palette, every tool.** Every port reads the same colors, and the 16
terminal colors are identical in Emacs, the VS Code terminal, Ghostty and
iTerm2. `tools/check.py` verifies this, and that syntax roles match between
Emacs and VS Code.

**Restrained type styles.** Italic is for comments, docs, quotes and
Markdown italics. In code, bold is kept for warnings and errors.

**Low glare, low blue.** Text on dark is capped at 11:1, because brighter
text can look like it glows at night. Text and grays are a warm cream rather than white, the light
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

Disabled items, decorative borders and indent guides are exempt, as in WCAG.

### Color palette

<!-- BEGIN GENERATED PALETTE -->
#### Ochre (dark)

![Ochre palette](assets/palette-ochre.png)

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
| `fg` | `#DBD0B9` | 0.860 / 0.033 / 85° | 10.5:1 | Body text |
| `fg-bright` | `#E9DDC5` | 0.901 / 0.035 / 85° | 12.0:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.815 / 0.122 / 79° | `#48371B` | `#5B4318` | `#CBA058` | `#EDB960` | `#FED89A` | 9.0:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.764 / 0.078 / 183° | `#28403C` | `#2C4F49` | `#67A69C` | `#77C3B7` | `#9DDCD1` | 7.9:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.806 / 0.078 / 121° | `#3D422F` | `#495035` | `#9FAC7D` | `#B8C88F` | `#D4E3B2` | 9.0:1 | Strings, additions |
| `woad` | 0.717 / 0.041 / 245° | `#333C43` | `#3E4953` | `#798D9E` | `#8FA7BC` | `#ADC1D3` | 6.5:1 | Types, classes, namespaces, links, info |
| `madder` | 0.735 / 0.095 / 355° | `#4B323B` | `#5E3C49` | `#B77A91` | `#D990AC` | `#EFAFC7` | 6.6:1 | Numbers, constants, enum members |
| `sienna` | 0.754 / 0.090 / 55° | `#493629` | `#5D402D` | `#BA8866` | `#DCA077` | `#F2BD9A` | 7.2:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.734 / 0.135 / 27° | `#4E2A26` | `#65322D` | `#CB7269` | `#F2857A` | `#FFAAA0` | 6.5:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 for every hue; `soft` -0.085 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](assets/palette-ochre-light.png)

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

Accent steps: `tint` at L 0.905 and `muted` at L 0.850 for every hue; `soft` +0.045 and `strong` -0.090 from each accent's base lightness.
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
| `make chrome`         | Chrome themes, `dist/ochre-theme[-light]-chrome-<version>.zip` |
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

### Layout

| Path                            | What                                                     |
| ------------------------------- | -------------------------------------------------------- |
| `Makefile`                      | Build, check and bundle targets                          |
| `tools/sources/ochre.json`      | VS Code theme template, written against role names       |
| `tools/variants.py`             | The colors of both themes                                |
| `tools/palette.py`              | Palette roles and terminal colors                        |
| `tools/colorspace.py`           | OKLCH to sRGB, WCAG contrast, color-blindness simulation |
| `tools/emacs.py`                | Writes `emacs/ochre-theme.el` and `ochre-light-theme.el` |
| `tools/vscode.py`               | Fills the VS Code template                               |
| `tools/terminals.py`            | Ghostty theme and iTerm2 color preset                    |
| `tools/chrome.py`               | Chrome theme extension                                   |
| `tools/swatches.py`             | Palette image in `assets/`                               |
| `tools/docs.py`                 | Palette tables in the READMEs                            |
| `tools/build.py`                | Runs all of the above                                    |
| `tools/check.py`                | Cross-port consistency checks                            |
| `tools/screens/`                | Renders the README screenshots                           |
| `emacs/ochre-common.el`         | Emacs faces, written against role names                  |
| `emacs/ochre*-theme.el`         | Generated: palette + `ochre-common-apply`                |
| `vscode/`                       | VS Code extension; `themes/` is generated                |
| `ghostty/`, `iterm/`, `chrome/` | Terminal and browser themes; generated                   |

To change a color, edit `tools/variants.py`, then run `make check`. To
change which color something in VS Code uses, edit
`tools/sources/ochre.json`.

### Emacs

```elisp
(add-to-list 'custom-theme-load-path "/path/to/midnight-theme/emacs")
(load-theme 'ochre t)        ; or 'ochre-light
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

Then pick **Ochre** or **Ochre Light** under *Preferences: Color Theme*. To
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

This follows the system appearance; use `theme = Ochre` to stay dark.
Reload the config with `cmd+shift+,`.

### iTerm2

Run `open iterm/*.itermcolors`, or use *Settings → Profiles → Colors →
Color Presets… → Import…*, then pick **Ochre** or **Ochre Light** from the same menu.

### Chrome

1. Open `chrome://extensions` and turn on **Developer mode**.
2. Click **Load unpacked** and choose the `chrome/Ochre` or
   `chrome/Ochre Light` folder.

The window frame and tab strip use the darkest surface, the active tab and
toolbar match the editor background, and the address bar is a raised
input. To go back to the default look, open `chrome://settings/appearance`
and click **Reset to default**.
