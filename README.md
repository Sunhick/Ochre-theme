### Loam theme

A soft twilight theme for Emacs, VS Code, Ghostty and iTerm2, made for long
sessions at night. Surfaces are a warm charcoal, text is a warm cream, and
the accents are matte earthy colors: clay, copper, amber, moss, sage, slate
and plum.

**Emacs**

![Loam in Emacs](assets/screenshot-dark-emacs.png)

**VS Code**

![Loam in VS Code](assets/screenshot-dark-vscode.png)

**Ghostty**

![Loam in Ghostty](assets/screenshot-dark-ghostty.png)

Screenshots are rendered from each tool's real output by
`tools/screens/render.py`: Emacs's own fontification, VS Code's TextMate
engine with its bundled grammars, and real `git` and `ls` output mapped
through the Ghostty theme.

### Design language

Every color is derived in OKLCH, a perceptual color space, so equal steps
in lightness look equal and colors at the same lightness look equally
bright.

**Night first.** Nothing is pure black, pure white or neon. The editor
background sits at OKLCH lightness 0.277, a medium-dark depth: dark enough to rest the eyes in a dim room, light enough that text
doesn't glare against it. Body text is about 10:1 against the background,
which keeps every character crisp without the halo that higher contrast
causes at night.

**Warm charcoal surfaces, cream text.** Every surface is a warm charcoal
(hue 58°) with very low chroma, so it never competes with the accents, and
green text such as strings and functions sits on a neutral ground instead of
a green one. Background steps are small and even (0.030 apart in
lightness), so chrome, editor, current line and popups layer smoothly. Text
steps are wider, so body text, docs, comments and line numbers are clearly
different levels. Along the ramp the hue glides from charcoal (58°) to cream
(88°) and chroma grows slightly, so text and grays stay warm and surface,
grays and text read as one family.

**Elevation by lightness.** Deeper is further back. Window chrome (sidebar,
tabs, status bar) is the deepest surface, the editor sits one step up, and
popups, menus and the mode line are raised above it. Selection is a clear
step lighter than anything it can sit on.

**Matte earthy accents, graded lightness.** Warm and matte are separate
choices. Warm is about hue: the accents stay in a warm, earthy range, with
no neon blue or violet, and blue is a muted slate. Matte is about
saturation and glow: chroma is about a quarter lower than a typical pastel
theme and lightness is held back slightly, so the colors look like flat
paint rather than light and nothing glows at night. Lightness is graded by
hue, with amber brightest and the reds deepest, the way natural pigments
differ in value. Hues are
spaced so even at low chroma every pair stays easy to tell apart. Errors
keep the most chroma so they stay urgent.

**Hue carries meaning.** Each hue has one job, and keeps it in every
language and in both editors. Grammars name
the same idea differently (Go calls `int` `storage.type.numeric.go`, C#
calls it `keyword.type.int.cs`), so the VS Code theme has per-language rules
that map them back onto these roles.

| Accent   | Hue  | Role                                        | Why this color |
| -------- | ---- | ------------------------------------------- | -------------- |
| `clay`   | 14°  | Keywords, tags, prompts                     | Keywords are everywhere, so they get a smooth, muted clay rather than a hot red that would tire the eye. |
| `moss`   | 120° | Functions and methods                       | Yellow-green marks the names you navigate by without competing with keywords. |
| `sage`   | 160° | Strings, additions                          | A soft green reads as literal text, and as "added" in diffs. |
| `amber`  | 84°  | Types, warnings, cursor, headings, search   | The brightest accent, for structure and for the cursor and search, where the eye should land. |
| `plum`   | 322° | Numbers, constants, enum members            | A dusty mauve sets fixed values apart from the warm reds and oranges. |
| `copper` | 56°  | Builtins, macros, decorators, escapes, self | Orange marks what the language and runtime provide, and special characters inside strings. |
| `slate`  | 225° | Parameters, properties, links, info         | A muted blue keeps data visible without a cold glare. |
| `rose`   | 28°  | Errors, deletions                           | The most saturated color, kept for problems. |

Plain variables and calls stay in body text, and operators and punctuation
use `fg-dim`, so the accents only mark things worth noticing.

**Tonal steps.** Each accent comes in five steps on the same hue, so
related UI shares a color instead of inventing new ones. `tint` and `muted`
use one lightness for every hue, so diff and search backgrounds line up;
`soft` and `strong` are offsets from each accent's own lightness.

| Step     | Use |
| -------- | --- |
| `tint`   | Subtle background: diff lines, lazy search matches, hovered symbols |
| `muted`  | Stronger background: changed words in a diff, badges, status items |
| `soft`   | Secondary text: gutter marks, inlay hints, inactive accents |
| base     | Syntax color |
| `strong` | Emphasis: text on a `muted` background, terminal bright colors |

**One role, one color, everywhere.** A role gets the same color in every
editor, every language and every terminal:

- Tags take the function color and attributes the property color, as
  Emacs's own HTML and XML modes do. CSS selectors are `moss`, CSS
  properties `slate`.
- Config files read like code: section headers `amber`, keys `slate`,
  quoted values `sage`, numbers `plum`, `export` and other keywords `clay`.
- In git buffers the commit subject is `amber`, rebase actions `clay` and
  hashes `comment`, as in magit.
- Amber is the one UI accent for attention: cursor, search, active tab,
  current line number, focus borders, buttons and badges.
- The 16 terminal colors are defined once (`term-*` roles) and shared by
  Emacs, the VS Code terminal, Ghostty and iTerm2.

`tools/check.py` enforces this: it compares every syntax role between
Emacs and VS Code, the terminal colors across all four ports, and the
contrast targets below.

**Restrained type styles.** Italic is only for comments, docs and
`self`/`this`. Bold is only for headings, the buffer name, the current line
number and search matches. Everything else is regular weight.

**Contrast targets** (WCAG 2, against the editor background):

| Text                      | Target  | Actual |
| ------------------------- | ------- | ------ |
| Body text                 | 10–12:1 | 10.3:1 |
| Syntax accents            | ≥ 7:1   | 7.2–8.7:1 |
| Errors                    | ≥ 6:1   | 6.4:1  |
| Docs, operators           | ≥ 7:1   | 7.5:1  |
| Comments                  | ≥ 4.5:1 | 5.1:1  |
| Line numbers, inlay hints | ≥ 3:1   | 3.5:1  |

### Color palette

<!-- BEGIN GENERATED PALETTE -->
#### Loam (dark)

![Loam palette](assets/palette-dark.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#241F1C` | 0.245 / 0.010 / 55° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#2C2723` | 0.277 / 0.011 / 58° | 1.0:1 | Editor background |
| `bg-hl` | `#342E2A` | 0.307 / 0.012 / 60° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#3C3630` | 0.337 / 0.013 / 62° | 1.2:1 | Popups, mode line, tooltips |
| `region` | `#474039` | 0.377 / 0.015 / 65° | 1.4:1 | Selection, matching paren |
| `border` | `#534C44` | 0.420 / 0.016 / 68° | 1.7:1 | Borders, dividers, whitespace marks |
| `guide` | `#675F55` | 0.490 / 0.018 / 72° | 2.4:1 | Active indent guide, scrollbar thumb |
| `faint` | `#837A6F` | 0.585 / 0.020 / 76° | 3.5:1 | Line numbers, inlay hints |
| `comment` | `#A09788` | 0.680 / 0.024 / 80° | 5.1:1 | Comments (italic) |
| `fg-dim` | `#C2B8A4` | 0.785 / 0.030 / 84° | 7.5:1 | Docs, operators, punctuation |
| `fg` | `#E2D7BC` | 0.880 / 0.038 / 88° | 10.3:1 | Body text |
| `fg-bright` | `#F3EBD4` | 0.940 / 0.032 / 90° | 12.4:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.755 / 0.115 / 28° | `#4B302C` | `#72423C` | `#BF7369` | `#F09286` | `#FFAEA2` | 6.4:1 | Errors, deletions |
| `clay` | 0.790 / 0.064 / 14° | `#433334` | `#65494B` | `#B4888B` | `#E1AAAE` | `#F3C3C6` | 7.4:1 | Keywords, tags, prompts |
| `copper` | 0.785 / 0.085 / 56° | `#443429` | `#674A35` | `#B78868` | `#E4AB84` | `#F5C4A2` | 7.4:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.830 / 0.088 / 84° | `#403725` | `#5F4F2E` | `#B89E6B` | `#E2C384` | `#F6DBA5` | 8.7:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.805 / 0.082 / 120° | `#363A2A` | `#4D5536` | `#94A170` | `#B8C88C` | `#D0DDAA` | 8.2:1 | Functions and methods |
| `sage` | 0.790 / 0.064 / 160° | `#2E3C34` | `#3F584A` | `#78A08A` | `#97C8AD` | `#B3DDC5` | 7.9:1 | Strings, additions |
| `slate` | 0.785 / 0.052 / 225° | `#2E3A3F` | `#3F555E` | `#779AA8` | `#96C1D2` | `#B1D6E5` | 7.6:1 | Parameters, properties, links, info |
| `plum` | 0.780 / 0.064 / 322° | `#3E343F` | `#5B4A5E` | `#A288A6` | `#CBAAD0` | `#DFC3E3` | 7.2:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.340 and `muted` at L 0.435 for every hue; `soft` -0.120 and `strong` +0.070 from each accent's base lightness.
<!-- END GENERATED PALETTE -->

### Layout

| Path                       | What                                              |
| -------------------------- | ------------------------------------------------- |
| `tools/colorspace.py`      | OKLCH to sRGB and WCAG contrast                   |
| `tools/palette.py`         | Roles and hues shared by every variant            |
| `tools/variants.py`        | Lightness and chroma per variant (dark today)     |
| `tools/emacs.py`           | Writes `emacs/<theme>-theme.el` per variant       |
| `tools/vscode.py`          | VS Code workbench, syntax and semantic rules      |
| `tools/terminals.py`       | Ghostty theme and iTerm2 color preset             |
| `tools/swatches.py`        | Palette images in `assets/`                       |
| `tools/docs.py`            | Palette tables in the READMEs                     |
| `tools/build.py`           | Runs all of the above for every variant           |
| `tools/check.py`           | Cross-port consistency and contrast checks        |
| `tools/screens/`           | Renders the README screenshots (`render.py`)      |
| `emacs/loam-common.el` | Emacs faces, written against role names           |
| `emacs/loam-theme.el`  | Generated: dark palette + `loam-common-apply` |
| `vscode/`                  | VS Code extension; `themes/` is generated         |
| `ghostty/`, `iterm/`         | Terminal themes; generated                        |

To change a color, edit `tools/variants.py` (lightness, chroma) or
`tools/palette.py` (hues, roles), then run `python3 tools/build.py` and
`python3 tools/check.py`. To refresh the screenshots, run
`cd tools/screens && npm install && python3 render.py` (needs Emacs.app,
Visual Studio Code.app and Google Chrome.app).

**Adding a light variant.** Add an entry to `VARIANTS` in
`tools/variants.py` with `kind: "light"` and an inverted ramp: light
backgrounds, dark text, accents around L 0.50 and tints near L 0.95. The
build writes `emacs/loam-light-theme.el`, a second VS Code theme, its
swatches and its palette table. Faces and syntax rules are shared, so
nothing else changes.

### Emacs

```elisp
(add-to-list 'custom-theme-load-path "/path/to/midnight-theme/emacs")
(load-theme 'loam t)
```

Supports built-in faces, tree-sitter font-lock (Emacs 29+), Emacs Lisp
(shorthands, edebug, eros, highlight-quoted, highlight-defined,
highlight-numbers, lisp-extra-font-lock, paren-face), conf-mode and
dotenv files, git-commit and git-rebase (magit), nxml, web-mode, css-mode,
tab bar, line
numbers, isearch, show-paren, diff, diff-hl, dired, whitespace, org,
markdown, magit, company, corfu, vertico, orderless, marginalia, consult,
flycheck, flymake, eglot, lsp-mode, which-key, rainbow-delimiters and ANSI
colors.

### VS Code

Covers the whole workbench, TextMate syntax colors with per-language rules,
and semantic highlighting. See [vscode/README.md](vscode/README.md).

```sh
cd vscode
npx @vscode/vsce package
code --install-extension loam-theme-3.0.0.vsix
```

### Ghostty

Copy the theme into Ghostty's themes folder and select it:

```sh
mkdir -p ~/.config/ghostty/themes
cp ghostty/Loam ~/.config/ghostty/themes/
echo 'theme = Loam' >> ~/.config/ghostty/config
```

Reload the config with `cmd+shift+,`.

### iTerm2

Open *Settings → Profiles → Colors → Color Presets… → Import…*, choose
`iterm/Loam.itermcolors`, then pick **Loam** from the same menu. Or
run `open iterm/Loam.itermcolors` to import it.
