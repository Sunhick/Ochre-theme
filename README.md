### Ochre theme

A soft twilight theme for Emacs, VS Code, Ghostty, iTerm2 and Chrome, made
for long sessions at night. It is the Ochre & Basalt palette with its
surfaces washed out: a soft olive-gray basalt, cool cream-gray text, and
fired-clay accents in terracotta, amber, teal, khaki, rose and blue.

**Emacs**

![Ochre in Emacs](assets/screenshot-ochre-emacs.png)

**VS Code**

![Ochre in VS Code](assets/screenshot-ochre-vscode.png)

**Ghostty**

![Ochre in Ghostty](assets/screenshot-ochre-ghostty.png)

Screenshots are rendered from each tool's real output by
`tools/screens/render.py`: Emacs's own fontification, VS Code's TextMate
engine with its bundled grammars, and real `git` and `ls` output mapped
through the Ghostty theme.

### Design language

Ochre keeps the Ochre & Basalt colors exactly as given and changes one
thing: every background and border is lifted by the same OKLCH lightness
step (+0.046). The rules below describe how the result is put together.

**Night first, washed out.** Nothing is pure black, pure white or neon. The
editor sits at OKLCH lightness 0.280 (`#292926`), a softened, slightly
washed-out depth: a soft gray rather than near-black, so the screen never
feels like a hole in a dark room. Body text is about 11:1 against it.

**Basalt surfaces.** Every surface is the same near-neutral olive-gray
(hue about 100°) with very little chroma, so it never competes with the
accents. Because the whole ramp moved by one step, the original spacing
between surfaces is kept exactly.

**Elevation by lightness.** Deeper is further back. Window chrome (activity
bar, status bar, title bar) is the deepest surface (`#1E1F1D`), the sidebar
and panels sit one step up (`#242421`), then the editor (`#292926`), and the
current line, popups and menus are raised above it (`#32312D`). Selection
(`#3C3C37`) is lighter than anything it can sit on.

**Cool cream-gray text.** Text is a cool, slightly warm-gray cream
(`#E2E1D9`), dimmed for operators and descriptions (`#B0ABA0`) and grayer
still for comments (`#807C73`) and line numbers (`#595750`).

**Fired-clay accents.** The accents come from fired clay and earth
pigments: terracotta, amber, teal, khaki, rose and a dusty blue. They are
warm and earthy, with no neon, and carry more saturation than a pastel
theme, so syntax reads clearly against the soft background.

**Hue carries meaning.** Each color has one job:

| Color      | Hex       | Role                                  | Contrast |
| ---------- | --------- | ------------------------------------- | -------- |
| Text       | `#E2E1D9` | Body text, variables                  | 11.1:1   |
| Terracotta | `#D17B58` | Keywords, tags, Markdown bold         | 4.6:1    |
| Amber      | `#DFAC68` | Functions, cursor, active tab, badges | 7.1:1    |
| Teal       | `#76A898` | Strings, links, added lines           | 5.4:1    |
| Khaki      | `#C9BA8D` | Types, classes, namespaces            | 7.6:1    |
| Rose       | `#C47E93` | Numbers, constants                    | 4.7:1    |
| Blue       | `#7E9BB8` | Escapes, regex, macros, info          | 5.0:1    |
| Red        | `#D9665B` | Errors, deleted lines                 | 4.2:1    |
| Gray       | `#807C73` | Comments (italic)                     | 3.5:1    |
| Dim gray   | `#595750` | Line numbers                          | 2.0:1    |

Variables, parameters and properties stay in plain or slightly dimmed
text, and operators and punctuation use the dimmed text color, so the
accents only mark things worth noticing.

**One accent for attention.** Amber is the UI accent: cursor, current line
number, active tab and panel title, buttons, badges, progress bar and focus
rings. Search matches use a terracotta tint so they stand apart from
selection.

**One palette, every tool.** Emacs, Ghostty, iTerm2 and Chrome use the same
colors as the VS Code theme, and the 16 terminal colors are identical in
Emacs, the VS Code terminal, Ghostty and iTerm2 (`tools/check.py` verifies
this).

**Restrained type styles.** Italic is for comments and Markdown italics.
Bold is for headings and Markdown bold. Everything else is regular weight.

**Contrast, as given.** Contrast is the WCAG 2 ratio against the editor
background. The colors were made for a darker background, so on the
washed-out one several fall below the usual targets (4.5:1 for text, 3:1
for line numbers), and the palette is not tuned for color blindness. Both
are deliberate: the colors are kept exactly as given.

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
| `faint` | `#595750` | 0.456 / 0.011 / 94° | 2.0:1 | Line numbers, inlay hints |
| `comment` | `#807C73` | 0.587 / 0.014 / 87° | 3.5:1 | Comments (italic) |
| `fg-dim` | `#B0ABA0` | 0.742 / 0.017 / 86° | 6.4:1 | Docs, operators, punctuation |
| `fg` | `#E2E1D9` | 0.908 / 0.011 / 101° | 11.1:1 | Body text |
| `fg-bright` | `#F0EFE9` | 0.951 / 0.008 / 99° | 12.7:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.647 / 0.147 / 27° | `#52302C` | `#743731` | `#A74A41` | `#D9665B` | `#E78378` | 4.2:1 | Errors, deletions |
| `clay` | 0.669 / 0.118 / 43° | `#4D3329` | `#6C3E2B` | `#A25C40` | `#D17B58` | `#E09577` | 4.6:1 | Keywords, tags, prompts |
| `copper` | 0.707 / 0.079 / 140° | `#333E30` | `#3E5239` | `#688660` | `#87AD7E` | `#A1C198` | 5.8:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.790 / 0.062 / 92° | `#3F3A2D` | `#534B34` | `#A19570` | `#C9BA8D` | `#DDD1AA` | 7.6:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.777 / 0.104 / 73° | `#463825` | `#604622` | `#B28952` | `#DFAC68` | `#F1C48B` | 7.1:1 | Functions and methods |
| `sage` | 0.691 / 0.058 / 173° | `#303E39` | `#38524A` | `#598275` | `#76A898` | `#92BCAE` | 5.4:1 | Strings, additions |
| `slate` | 0.678 / 0.054 / 249° | `#333C44` | `#3E4E5D` | `#5F778E` | `#7E9BB8` | `#97B0C9` | 5.0:1 | Parameters, properties, links, info |
| `plum` | 0.672 / 0.090 / 0° | `#49343A` | `#643F4A` | `#975F70` | `#C47E93` | `#D597A9` | 4.7:1 | Numbers, constants, enum members |

These colors are used exactly as given and are not tuned to the contrast and color-blindness targets.
<!-- END GENERATED PALETTE -->

### Building

Everything is generated from `tools/variants.py` (and, for VS Code,
`tools/sources/ochre.json`). The Makefile wraps the build:

| Command               | What it does                                                 |
| --------------------- | ------------------------------------------------------------ |
| `make`                | List the targets                                             |
| `make build`          | Regenerate every port                                        |
| `make check`          | Build, then run the consistency checks                       |
| `make dist`           | Build, check and write every bundle to `dist/`               |
| `make vsix`           | VS Code extension, `dist/ochre-theme-<version>.vsix`         |
| `make chrome`         | Chrome theme, `dist/ochre-theme-chrome-<version>.zip`        |
| `make emacs`          | Byte-compile, then `dist/ochre-theme-emacs-<version>.tar.gz` |
| `make terminals`      | `dist/Ochre.ghostty` and `dist/Ochre.itermcolors`            |
| `make screens`        | Re-render the README screenshots                             |
| `make install-vscode` | Build the `.vsix` and install it into VS Code                |
| `make clean`          | Remove `dist/` and build leftovers                           |

The VS Code and screenshot targets need Node. If `npx` or `npm` on your
path is broken, point the Makefile at another one, for example
`make NPX=~/.nvm/versions/node/v22.14.0/bin/npx vsix`. Screenshots also
need Emacs.app, Visual Studio Code.app and Google Chrome.app.

### Layout

| Path                            | What                                                     |
| ------------------------------- | -------------------------------------------------------- |
| `Makefile`                      | Build, check and bundle targets                          |
| `tools/sources/ochre.json`      | The VS Code theme, used verbatim                         |
| `tools/variants.py`             | The Ochre colors for the other ports                     |
| `tools/palette.py`              | Palette roles and terminal colors                        |
| `tools/colorspace.py`           | OKLCH to sRGB, WCAG contrast, color-blindness simulation |
| `tools/emacs.py`                | Writes `emacs/ochre-theme.el`                            |
| `tools/vscode.py`               | VS Code generator (used by tuned variants)               |
| `tools/terminals.py`            | Ghostty theme and iTerm2 color preset                    |
| `tools/chrome.py`               | Chrome theme extension                                   |
| `tools/swatches.py`             | Palette image in `assets/`                               |
| `tools/docs.py`                 | Palette tables in the READMEs                            |
| `tools/build.py`                | Runs all of the above                                    |
| `tools/check.py`                | Cross-port consistency checks                            |
| `tools/screens/`                | Renders the README screenshots                           |
| `emacs/ochre-common.el`         | Emacs faces, written against role names                  |
| `emacs/ochre-theme.el`          | Generated: palette + `ochre-common-apply`                |
| `vscode/`                       | VS Code extension; `themes/` is generated                |
| `ghostty/`, `iterm/`, `chrome/` | Terminal and browser themes; generated                   |

To change a color, edit `tools/sources/ochre.json` (VS Code) and the
matching entry in `tools/variants.py` (other ports), then run `make check`.

### Emacs

```elisp
(add-to-list 'custom-theme-load-path "/path/to/midnight-theme/emacs")
(load-theme 'ochre t)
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

Then pick **Ochre** under *Preferences: Color Theme*. See
[vscode/README.md](vscode/README.md).

### Ghostty

```sh
mkdir -p ~/.config/ghostty/themes
cp ghostty/Ochre ~/.config/ghostty/themes/
echo 'theme = Ochre' >> ~/.config/ghostty/config
```

Reload the config with `cmd+shift+,`.

### iTerm2

Run `open iterm/Ochre.itermcolors`, or use *Settings → Profiles → Colors →
Color Presets… → Import…*, then pick **Ochre** from the same menu.

### Chrome

1. Open `chrome://extensions` and turn on **Developer mode**.
2. Click **Load unpacked** and choose the `chrome/Ochre` folder.

The window frame and tab strip use the deepest surface, the active tab and
toolbar match the editor background, and the address bar is a raised
input. To go back to the default look, open `chrome://settings/appearance`
and click **Reset to default**.
