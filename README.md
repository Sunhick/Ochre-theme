### Ochre theme

Two earthy themes for Emacs, VS Code, Ghostty, iTerm2 and Chrome, with
fired-clay accents in terracotta, amber, teal, khaki, rose and blue:

- **Ochre**, a soft olive-gray basalt for long sessions at night.
- **Ochre Light**, book paper for working in daylight.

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

**One for the night, one for the day.** Nothing is pure black, pure white
or neon. Ochre's editor is a soft gray (`#292926`) rather than near-black, so
the screen never feels like a hole in a dark room. Ochre Light's is the
cream of a book page (`#F8EDD5`) rather than white, so it doesn't glare. Body text is
about 11:1 on both.

**Quiet surfaces.** Ochre's surfaces are a near-neutral olive-gray. Ochre
Light's are tinted like book paper, and its text and grays carry the same
warmth, like ink on a page. Neither competes with the accents. Window
chrome is the darkest surface, then the sidebar and panels, then the
editor. The current line, popups and selection step from the editor toward
the text color.

**Fired-clay accents.** The accents come from fired clay and earth
pigments. Ochre Light uses the same hues, deepened to read on paper.

**Hue carries meaning.** Each color has one job, in every editor:

| Color      | Ochre     | Contrast | Ochre Light | Contrast | Role                                            |
| ---------- | --------- | -------- | ----------- | -------- | ----------------------------------------------- |
| Text       | `#E2E1D9` | 11.1:1   | `#3A3026`   | 11.1:1   | Body text, variables                            |
| Terracotta | `#E58D62` | 5.8:1    | `#8A4024`   | 6.4:1    | Keywords, tags, Markdown bold                   |
| Amber      | `#E0AD67` | 7.2:1    | `#8D5B00`   | 5.0:1    | Functions, headings, cursor, active tab, badges |
| Teal       | `#80B5A2` | 6.3:1    | `#2E6C60`   | 5.3:1    | Strings, added lines                            |
| Khaki      | `#CBC09B` | 8.0:1    | `#6F6040`   | 5.3:1    | Types, classes, namespaces                      |
| Rose       | `#D08BAB` | 5.5:1    | `#964E74`   | 5.0:1    | Numbers, constants                              |
| Blue       | `#85A2C2` | 5.5:1    | `#4F6888`   | 4.9:1    | Escapes, regex, macros, info                    |
| Red        | `#E8747B` | 5.0:1    | `#AE414B`   | 4.9:1    | Errors, deleted lines                           |
| Gray       | `#A8A398` | 5.8:1    | `#5F564B`   | 6.2:1    | Comments (italic)                               |
| Dim gray   | `#74726B` | 3.0:1    | `#8E8377`   | 3.2:1    | Line numbers                                    |

Variables, parameters and properties stay in plain or slightly dimmed
text, and operators use the dimmed text color, so the accents only mark
things worth noticing.

**One accent for attention.** Amber is the UI accent: cursor, current line
number, active tab and panel title, buttons, badges, progress bar and focus
rings. In VS Code, search matches use a terracotta tint so they stand apart
from selection.

**One palette, every tool.** Every port reads the same colors, and the 16
terminal colors are identical in Emacs, the VS Code terminal, Ghostty and
iTerm2. `tools/check.py` verifies this, and that syntax roles match between
Emacs and VS Code.

**Restrained type styles.** Italic is for comments, docs, quotes and
Markdown italics. In code, bold is kept for warnings and errors.

**Checked contrast.** Contrast is the WCAG 2 ratio against the editor
background. `tools/check.py` requires at least 5.5:1 for comments, 4.8:1
for accents and 3:1 for line numbers. It also checks that pairs that carry a
signal (keywords and errors, functions and types, added and removed lines)
stay distinct under simulated color blindness. Not every pair does: strings
and numbers look alike with deuteranopia in Ochre.

### Color palette

<!-- BEGIN GENERATED PALETTE -->
#### Ochre (dark)

![Ochre palette](assets/palette-ochre.png)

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
| `rose` | 0.695 / 0.144 / 18° | `#502A2C` | `#673033` | `#B6575D` | `#E8747B` | `#FC969A` | 5.0:1 | Errors, deletions |
| `clay` | 0.726 / 0.122 / 46° | `#503224` | `#653C28` | `#B56D4A` | `#E58D62` | `#FAAC87` | 5.8:1 | Keywords, tags, prompts |
| `copper` | 0.716 / 0.087 / 132° | `#343E2B` | `#3E4D32` | `#6F885A` | `#8FAF76` | `#ADC897` | 5.9:1 | Terminal green, nested brackets and headings |
| `amber` | 0.807 / 0.051 / 93° | `#3E3A2E` | `#4D4837` | `#A49A7C` | `#CBC09B` | `#E5DCBC` | 8.0:1 | Types, classes, namespaces |
| `moss` | 0.780 / 0.106 / 74° | `#483721` | `#5A4322` | `#B38A51` | `#E0AD67` | `#F7CA8F` | 7.2:1 | Functions, builtins, headings, warnings, cursor, UI accent |
| `sage` | 0.730 / 0.062 / 170° | `#31433D` | `#395249` | `#638E7F` | `#80B5A2` | `#A1CEBD` | 6.3:1 | Strings, additions |
| `slate` | 0.702 / 0.057 / 251° | `#323C47` | `#3B4958` | `#667D97` | `#85A2C2` | `#A3BCD8` | 5.5:1 | Escapes, regex, macros, links, info |
| `plum` | 0.716 / 0.093 / 350° | `#4A333D` | `#5D3C4B` | `#A36B85` | `#D08BAB` | `#E6A9C4` | 5.5:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.350 and `muted` at L 0.400 for every hue; `soft` -0.120 and `strong` +0.085 from each accent's base lightness.

#### Ochre Light (light)

![Ochre Light palette](assets/palette-ochre-light.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#E8DDC5` | 0.900 / 0.034 / 86° | 1.2:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#F8EDD5` | 0.948 / 0.034 / 86° | 1.0:1 | Editor background |
| `bg-hl` | `#EEE3CB` | 0.918 / 0.034 / 86° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#EEE3CB` | 0.918 / 0.034 / 86° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#DDD2BA` | 0.866 / 0.034 / 86° | 1.3:1 | Selection, matching paren |
| `border` | `#D0C5AE` | 0.826 / 0.034 / 85° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#B5A99D` | 0.742 / 0.022 / 67° | 2.0:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8E8377` | 0.616 / 0.022 / 70° | 3.2:1 | Line numbers, inlay hints |
| `comment` | `#6A6055` | 0.495 / 0.021 / 70° | 5.3:1 | Inactive tabs, hints, secondary labels |
| `fg-dim` | `#5A5045` | 0.438 / 0.022 / 70° | 6.8:1 | Docs, operators, punctuation |
| `fg` | `#3A3026` | 0.317 / 0.022 / 67° | 11.1:1 | Body text |
| `fg-bright` | `#241C12` | 0.233 / 0.022 / 73° | 14.5:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.528 / 0.142 / 18° | `#FACECE` | `#FCB3B4` | `#C65C63` | `#AE414B` | `#8D2834` | 4.9:1 | Errors, deletions |
| `clay` | 0.462 / 0.109 / 41° | `#F7D8CD` | `#F4C0AD` | `#A1593E` | `#8A4024` | `#6C280C` | 6.4:1 | Keywords, tags, prompts |
| `copper` | 0.501 / 0.080 / 136° | `#D8E4D2` | `#C0D6B7` | `#668557` | `#4E6E3F` | `#375429` | 5.0:1 | Terminal green, nested brackets and headings |
| `amber` | 0.495 / 0.051 / 86° | `#E5DFD3` | `#D7CDB8` | `#867758` | `#6F6040` | `#55472A` | 5.3:1 | Types, classes, namespaces |
| `moss` | 0.514 / 0.110 / 72° | `#F0DCC4` | `#E9C89F` | `#A4732E` | `#8D5B00` | `#6C4501` | 5.0:1 | Functions, builtins, headings, warnings, cursor, UI accent |
| `sage` | 0.487 / 0.067 / 179° | `#D5EAE5` | `#B7DCD3` | `#4A8377` | `#2E6C60` | `#155247` | 5.3:1 | Strings, additions |
| `slate` | 0.511 / 0.059 / 255° | `#D7E1EE` | `#BFCFE5` | `#677F9F` | `#4F6888` | `#384F6C` | 4.9:1 | Escapes, regex, macros, links, info |
| `plum` | 0.523 / 0.107 / 349° | `#F4D6E4` | `#EFBDD5` | `#AE678B` | `#964E74` | `#78365A` | 5.0:1 | Numbers, constants, enum members |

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
