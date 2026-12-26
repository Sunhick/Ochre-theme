### Ochre theme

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
white. Ochre's editor is a soft green slate (`#262B27`) rather than near-black, so
the screen never feels like a hole in a dark room. Ochre Light's is an
unbleached buff page (`#F4E6D7`) rather than white, so it doesn't glare. Body
text is about 11:1 on both.

**Quiet surfaces.** Ochre's surfaces are a near-neutral slate with a hint of green. Ochre
Light's carry the tint of the page, and so do its text and grays. Window
chrome is the darkest surface, then the sidebar and panels, then the
editor. The current line, popups and selection step from the editor toward
the text color.

**Hue carries meaning.** Each pigment has one job, in every editor:

| Color     | Ochre     | Contrast | Ochre Light | Contrast | Role                                                 |
| --------- | --------- | -------- | ----------- | -------- | ---------------------------------------------------- |
| Text      | `#E2E1D9` | 11.0:1   | `#382C24`   | 11.0:1   | Body text, variables                                 |
| Ochre     | `#EEBA61` | 8.1:1    | `#7E5300`   | 5.5:1    | Keywords, tags, headings, cursor, active tab, badges |
| Verdigris | `#71C3BE` | 7.0:1    | `#0F6E71`   | 4.9:1    | Functions, methods, decorators                       |
| Lichen    | `#B7C792` | 8.0:1    | `#4D663C`   | 5.2:1    | Strings, added lines                                 |
| Woad      | `#8BAAD3` | 6.0:1    | `#395786`   | 6.0:1    | Types, classes, namespaces, links                    |
| Madder    | `#CF85AA` | 5.2:1    | `#833354`   | 6.7:1    | Numbers, constants                                   |
| Sienna    | `#DA9F79` | 6.3:1    | `#753C22`   | 7.1:1    | Escapes, regex, macros, search matches               |
| Cinnabar  | `#EC7364` | 4.9:1    | `#B3353A`   | 4.9:1    | Errors, deleted lines                                |
| Gray      | `#A8A398` | 5.7:1    | `#5E5149`   | 6.2:1    | Comments (italic)                                    |
| Dim gray  | `#757469` | 3.0:1    | `#8D7E75`   | 3.2:1    | Line numbers                                         |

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

**Checked contrast.** Contrast is the WCAG 2 ratio against the editor
background. `tools/check.py` requires at least 5.5:1 for comments, 4.8:1
for accents and 3:1 for line numbers. It also checks that pairs that carry a
signal (keywords and errors, functions and types, strings and numbers,
added and removed lines) stay distinct under simulated color blindness.

### Color palette

<!-- BEGIN GENERATED PALETTE -->
#### Ochre (dark)

![Ochre palette](assets/palette-ochre.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#1C211D` | 0.241 / 0.011 / 151° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#262B27` | 0.283 / 0.010 / 151° | 1.0:1 | Editor background |
| `bg-hl` | `#2E332F` | 0.315 / 0.010 / 152° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#2E332F` | 0.315 / 0.010 / 152° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#393E3A` | 0.358 / 0.010 / 152° | 1.3:1 | Selection, matching paren |
| `border` | `#434844` | 0.396 / 0.009 / 152° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#535955` | 0.457 / 0.010 / 157° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#757469` | 0.557 / 0.017 / 103° | 3.1:1 | Line numbers, inlay hints |
| `comment` | `#938F86` | 0.651 / 0.014 / 87° | 4.5:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#B0ABA0` | 0.742 / 0.017 / 86° | 6.3:1 | Docs, operators, punctuation |
| `fg` | `#E2E1D9` | 0.908 / 0.011 / 101° | 11.0:1 | Body text |
| `fg-bright` | `#F0EFE9` | 0.951 / 0.008 / 99° | 12.5:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `ochre` | 0.818 / 0.122 / 79° | `#48371B` | `#5B4318` | `#C1964D` | `#EEBA61` | `#FFD99C` | 8.1:1 | Keywords, tags, headings, warnings, cursor, UI accent |
| `verdigris` | 0.764 / 0.081 / 191° | `#26403E` | `#294F4D` | `#589B97` | `#71C3BE` | `#98DCD7` | 7.0:1 | Functions, methods, builtins, decorators |
| `lichen` | 0.804 / 0.074 / 122° | `#3C4231` | `#495037` | `#93A075` | `#B7C792` | `#D3E2B4` | 8.0:1 | Strings, additions |
| `woad` | 0.730 / 0.069 / 256° | `#313B49` | `#3A495C` | `#6C85A6` | `#8BAAD3` | `#AAC5E9` | 6.0:1 | Types, classes, namespaces, links, info |
| `madder` | 0.704 / 0.102 / 349° | `#4B323E` | `#5E3B4D` | `#A26684` | `#CF85AA` | `#E5A4C3` | 5.2:1 | Numbers, constants, enum members |
| `sienna` | 0.750 / 0.087 / 54° | `#493629` | `#5C412F` | `#AD7D5E` | `#DA9F79` | `#F0BC9B` | 6.3:1 | Escapes, regex, macros, search matches, bold |
| `cinnabar` | 0.694 / 0.153 / 29° | `#512923` | `#682F28` | `#B9564A` | `#EC7364` | `#FE9688` | 4.9:1 | Errors, deletions |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 for every hue; `soft` -0.120 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](assets/palette-ochre-light.png)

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
