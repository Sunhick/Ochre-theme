### Loam theme

A soft twilight theme for Emacs, VS Code, Ghostty, iTerm2 and Chrome, made for long
sessions at night. Surfaces are a warm charcoal, text is a warm cream, and
the accents are matte earthy colors: clay, copper, amber, moss, sage, slate
and plum.

A second variant, **Earthenware**, keeps Loam's base and swaps in fired-clay
hues, made matte and graded the same way as Loam: terracotta keywords, amber functions, teal
strings, khaki types, rose constants and blue parameters. Backgrounds and
text are exactly Loam's, and it meets the same contrast and color-blindness
targets. Comments and doc comments are lichen moss green instead of gray.

A third variant, **Ochre**, is the "Ochre & Basalt" palette used exactly as
given: terracotta keywords, amber functions, teal strings and khaki types on
a dark olive-gray. VS Code uses its theme file verbatim
(`tools/sources/ochre.json`), and the other ports use its colors. It is not
tuned to the contrast and color-blindness targets above; comments are 4.0:1
and line numbers 2.3:1.

**Emacs**

![Loam in Emacs](assets/screenshot-dark-emacs.png)

**VS Code**

![Loam in VS Code](assets/screenshot-dark-vscode.png)

**Ghostty**

![Loam in Ghostty](assets/screenshot-dark-ghostty.png)

**Earthenware** in Emacs, VS Code and Ghostty

![Earthenware in Emacs](assets/screenshot-earthenware-emacs.png)
![Earthenware in VS Code](assets/screenshot-earthenware-vscode.png)
![Earthenware in Ghostty](assets/screenshot-earthenware-ghostty.png)

**Ochre** in Emacs, VS Code and Ghostty

![Ochre in Emacs](assets/screenshot-ochre-emacs.png)
![Ochre in VS Code](assets/screenshot-ochre-vscode.png)
![Ochre in Ghostty](assets/screenshot-ochre-ghostty.png)

Screenshots are rendered from each tool's real output by
`tools/screens/render.py`: Emacs's own fontification, VS Code's TextMate
engine with its bundled grammars, and real `git` and `ls` output mapped
through the Ghostty theme.

### Design language

Every color is derived in OKLCH, a perceptual color space, so equal steps
in lightness look equal and colors at the same lightness look equally
bright.

**Night first.** Nothing is pure black, pure white or neon. The editor
background sits at OKLCH lightness 0.300, a softened, slightly washed-out
depth: a warm gray rather than near-black, so the screen never feels like a hole in a dark room, and text
never glares against it. Body text is about 10:1 against the background, which
keeps every character crisp with gentle overall contrast.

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
no neon blue, and blue is a muted slate. Matte is about saturation and
glow: chroma is about a quarter lower than a typical pastel theme, so the
colors look like flat paint rather than light and nothing glows at night.
Lightness is graded by hue, the way natural pigments differ in value: amber
and sage are the lightest, moss and the reds the deepest. Errors keep the
most chroma so they stay urgent.

**Hue carries meaning.** Each hue has one job, and keeps it in every
language and in both editors. Grammars name
the same idea differently (Go calls `int` `storage.type.numeric.go`, C#
calls it `keyword.type.int.cs`), so the VS Code theme has per-language rules
that map them back onto these roles.

| Accent   | Hue  | Role                                        | Why this color |
| -------- | ---- | ------------------------------------------- | -------------- |
| `clay`   | 4°  | Keywords, tags, prompts                     | Keywords are everywhere, so they get a smooth, muted clay rather than a hot red that would tire the eye. |
| `moss`   | 110° | Functions and methods                       | A deeper olive marks the names you navigate by without competing with keywords. |
| `sage`   | 160° | Strings, additions                          | A light, soft green reads as literal text, and as "added" in diffs. |
| `amber`  | 84°  | Types, warnings, cursor, headings, search   | The lightest accent, for structure and for the cursor and search, where the eye should land. |
| `plum`   | 305° | Numbers, constants, enum members            | A dusty violet-mauve, the one cool hue besides slate, sets fixed values apart from the warm reds and oranges. |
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

**Readable with color blindness.** With red-green or blue-yellow color
blindness, hue differences fade and lightness is what remains. The
lightness grading is chosen so the colors that sit side by side in code
stay apart under simulated protanopia, deuteranopia and tritanopia:
keyword vs function, function vs string, function vs type, parameter vs
string, error vs warning, and added vs removed text and gutters. Diff line
backgrounds also differ in lightness (removed slightly darker, added
slightly lighter) for the same reason.

`tools/check.py` enforces all of this: it compares every syntax role
between Emacs and VS Code and the terminal colors across all four ports,
checks the contrast targets below, and checks harmony: the neutral ramp
rises steadily and holds its hue, every pair of accents stays distinct, and
the pairs above stay distinct under each simulated color-vision deficiency.

**Restrained type styles.** Italic is only for comments, docs and
`self`/`this`. Bold is only for headings, the buffer name, the current line
number and search matches. Everything else is regular weight.

**Contrast targets** (WCAG 2, against the editor background):

| Text                      | Target  | Actual |
| ------------------------- | ------- | ------ |
| Body text                 | ≥ 9:1   | 9.8:1  |
| Syntax accents            | ≥ 6:1   | 6.0–9.0:1 |
| Errors                    | ≥ 5:1   | 5.7–6.0:1 |
| Docs, operators           | ≥ 6.5:1 | 7.2:1  |
| Comments                  | ≥ 4.5:1 | 5.2:1  |
| Line numbers, inlay hints | ≥ 3:1   | 3.7:1  |
| Text on tinted highlights | ≥ 4.5:1 | 4.7:1 or more |

### Color palette

<!-- BEGIN GENERATED PALETTE -->
#### Loam (dark)

![Loam palette](assets/palette-dark.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#2A2522` | 0.269 / 0.009 / 53° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#312D2A` | 0.300 / 0.008 / 59° | 1.0:1 | Editor background |
| `bg-hl` | `#3A342F` | 0.330 / 0.012 / 62° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#413C38` | 0.360 / 0.010 / 61° | 1.3:1 | Popups, mode line, tooltips |
| `region` | `#4C4742` | 0.401 / 0.011 / 68° | 1.5:1 | Selection, matching paren |
| `border` | `#57514B` | 0.439 / 0.013 / 67° | 1.7:1 | Borders, dividers, whitespace marks |
| `guide` | `#6C655D` | 0.511 / 0.015 / 71° | 2.4:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8A847B` | 0.616 / 0.015 / 78° | 3.7:1 | Line numbers, inlay hints |
| `comment` | `#A79F92` | 0.706 / 0.021 / 80° | 5.2:1 | Comments (italic) |
| `fg-dim` | `#C4BBAA` | 0.795 / 0.026 / 83° | 7.2:1 | Docs, operators, punctuation |
| `fg` | `#E4DAC2` | 0.890 / 0.034 / 88° | 9.8:1 | Body text |
| `fg-bright` | `#F6EED8` | 0.950 / 0.030 / 90° | 11.8:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.755 / 0.116 / 28° | `#492F2B` | `#683832` | `#BF7369` | `#F09286` | `#FFAEA3` | 6.0:1 | Errors, deletions |
| `clay` | 0.784 / 0.064 / 4° | `#453639` | `#5E4349` | `#B18690` | `#DDA8B4` | `#F0C1CB` | 6.7:1 | Keywords, tags, prompts |
| `copper` | 0.785 / 0.085 / 55° | `#47372C` | `#614430` | `#B78868` | `#E4AB84` | `#F5C4A2` | 6.8:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.860 / 0.088 / 84° | `#423928` | `#594929` | `#C1A774` | `#ECCD8E` | `#FEE5B3` | 8.9:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.765 / 0.082 / 111° | `#3B3C2B` | `#4D4E2E` | `#909260` | `#B5B87A` | `#CBCE99` | 6.6:1 | Functions and methods |
| `sage` | 0.855 / 0.064 / 160° | `#36443C` | `#3F584A` | `#8CB49D` | `#ACDDC1` | `#C8F2DA` | 9.0:1 | Strings, additions |
| `slate` | 0.770 / 0.052 / 225° | `#303D42` | `#395059` | `#7395A3` | `#91BCCE` | `#ADD1E0` | 6.7:1 | Parameters, properties, links, info |
| `plum` | 0.781 / 0.064 / 305° | `#3D3844` | `#50475D` | `#9A8AAD` | `#C1AED9` | `#D6C5EB` | 6.7:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.350 and `muted` at L 0.415 for every hue; `soft` -0.120 and `strong` +0.070 from each accent's base lightness.

#### Earthenware (dark)

![Earthenware palette](assets/palette-earthenware.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#2A2522` | 0.269 / 0.009 / 53° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#312D2A` | 0.300 / 0.008 / 59° | 1.0:1 | Editor background |
| `bg-hl` | `#3A342F` | 0.330 / 0.012 / 62° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#413C38` | 0.360 / 0.010 / 61° | 1.3:1 | Popups, mode line, tooltips |
| `region` | `#4C4742` | 0.401 / 0.011 / 68° | 1.5:1 | Selection, matching paren |
| `border` | `#57514B` | 0.439 / 0.013 / 67° | 1.7:1 | Borders, dividers, whitespace marks |
| `guide` | `#6C655D` | 0.511 / 0.015 / 71° | 2.4:1 | Active indent guide, scrollbar thumb |
| `faint` | `#8A847B` | 0.616 / 0.015 / 78° | 3.7:1 | Line numbers, inlay hints |
| `comment` | `#A79F92` | 0.706 / 0.021 / 80° | 5.2:1 | Comments (italic) |
| `fg-dim` | `#C4BBAA` | 0.795 / 0.026 / 83° | 7.2:1 | Docs, operators, punctuation |
| `fg` | `#E4DAC2` | 0.890 / 0.034 / 88° | 9.8:1 | Body text |
| `fg-bright` | `#F6EED8` | 0.950 / 0.030 / 90° | 11.8:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.742 / 0.115 / 27° | `#492F2C` | `#683833` | `#BA6F67` | `#EB8E84` | `#FBA99F` | 5.7:1 | Errors, deletions |
| `clay` | 0.800 / 0.080 / 31° | `#483531` | `#63423C` | `#BF897F` | `#EDAB9E` | `#FEC4B9` | 7.1:1 | Keywords, tags, prompts |
| `copper` | 0.780 / 0.064 / 140° | `#343E33` | `#41513D` | `#819B7B` | `#A2C29B` | `#BCD7B5` | 7.0:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.850 / 0.060 / 91° | `#3E3A2E` | `#534B35` | `#B3A783` | `#DCCDA1` | `#F1E4BE` | 8.6:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.745 / 0.082 / 86° | `#413A2A` | `#584A2C` | `#9B8556` | `#C4A96F` | `#D7C08F` | 6.0:1 | Functions and methods |
| `sage` | 0.851 / 0.049 / 173° | `#37433F` | `#415750` | `#8EB0A5` | `#AED9CB` | `#CAEEE2` | 8.8:1 | Strings, additions |
| `slate` | 0.780 / 0.051 / 243° | `#333C43` | `#3E4E5B` | `#7C96AB` | `#9CBCD6` | `#B7D2E8` | 6.9:1 | Parameters, properties, links, info |
| `plum` | 0.761 / 0.068 / 358° | `#45363B` | `#5E434C` | `#AA7E8C` | `#D6A0B1` | `#E8B8C7` | 6.2:1 | Numbers, constants, enum members |

Accent steps: `tint` at L 0.350 and `muted` at L 0.415 for every hue; `soft` -0.120 and `strong` +0.070 from each accent's base lightness.

#### Ochre (dark)

![Ochre palette](assets/palette-ochre.png)

Contrast is the WCAG 2 ratio against `bg`.

| Role | Hex | OKLCH L / C / H | Contrast | Used for |
|------|-----|-----------------|----------|----------|
| `bg-deep` | `#141412` | 0.190 / 0.004 / 107° | 1.1:1 | Sidebars, tab strip, status bar, code blocks |
| `bg` | `#1E1E1B` | 0.234 / 0.006 / 107° | 1.0:1 | Editor background |
| `bg-hl` | `#262622` | 0.267 / 0.007 / 107° | 1.1:1 | Current line, inputs, header line |
| `bg-raised` | `#262622` | 0.267 / 0.007 / 107° | 1.1:1 | Popups, mode line, tooltips |
| `region` | `#30302B` | 0.307 / 0.009 / 107° | 1.3:1 | Selection, matching paren |
| `border` | `#3A3A34` | 0.346 / 0.010 / 107° | 1.5:1 | Borders, dividers, whitespace marks |
| `guide` | `#4A4A43` | 0.407 / 0.011 / 107° | 1.9:1 | Active indent guide, scrollbar thumb |
| `faint` | `#595750` | 0.456 / 0.011 / 94° | 2.3:1 | Line numbers, inlay hints |
| `comment` | `#807C73` | 0.587 / 0.014 / 87° | 4.0:1 | Comments (italic) |
| `fg-dim` | `#B0ABA0` | 0.742 / 0.017 / 86° | 7.3:1 | Docs, operators, punctuation |
| `fg` | `#E2E1D9` | 0.908 / 0.011 / 101° | 12.7:1 | Body text |
| `fg-bright` | `#F0EFE9` | 0.951 / 0.008 / 99° | 14.5:1 | Emphasis, selected items |

| Accent | OKLCH L / C / H | tint | muted | soft | base | strong | Contrast | Used for |
|--------|-----------------|---|---|---|---|---|----------|----------|
| `rose` | 0.647 / 0.147 / 27° | `#401F1B` | `#602520` | `#A74A41` | `#D9665B` | `#E78378` | 4.8:1 | Errors, deletions |
| `clay` | 0.669 / 0.118 / 43° | `#3B2319` | `#582C1A` | `#A25C40` | `#D17B58` | `#E09577` | 5.3:1 | Keywords, tags, prompts |
| `copper` | 0.707 / 0.079 / 140° | `#232D20` | `#2D4028` | `#688660` | `#87AD7E` | `#A1C198` | 6.6:1 | Builtins, macros, decorators, escapes, self |
| `amber` | 0.790 / 0.062 / 92° | `#2E2A1E` | `#413A23` | `#A19570` | `#C9BA8D` | `#DDD1AA` | 8.7:1 | Types, classes, warnings, cursor, headings |
| `moss` | 0.777 / 0.104 / 73° | `#352715` | `#4E3510` | `#B28952` | `#DFAC68` | `#F1C48B` | 8.1:1 | Functions and methods |
| `sage` | 0.691 / 0.058 / 173° | `#202D29` | `#274038` | `#598275` | `#76A898` | `#92BCAE` | 6.2:1 | Strings, additions |
| `slate` | 0.678 / 0.054 / 249° | `#232B33` | `#2D3C4B` | `#5F778E` | `#7E9BB8` | `#97B0C9` | 5.8:1 | Parameters, properties, links, info |
| `plum` | 0.672 / 0.090 / 0° | `#372329` | `#512E39` | `#975F70` | `#C47E93` | `#D597A9` | 5.4:1 | Numbers, constants, enum members |

These colors are used exactly as given and are not tuned to the contrast and color-blindness targets.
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
| `tools/chrome.py`          | Chrome theme extension                            |
| `tools/swatches.py`        | Palette images in `assets/`                       |
| `tools/docs.py`            | Palette tables in the READMEs                     |
| `tools/build.py`           | Runs all of the above for every variant           |
| `tools/check.py`           | Cross-port consistency and contrast checks        |
| `tools/sources/`           | Theme files used as is (Ochre)                    |
| `tools/screens/`           | Renders the README screenshots (`render.py`)      |
| `emacs/loam-common.el` | Emacs faces, written against role names           |
| `emacs/loam-theme.el`  | Generated: dark palette + `loam-common-apply` |
| `vscode/`                  | VS Code extension; `themes/` is generated         |
| `ghostty/`, `iterm/`, `chrome/` | Terminal and browser themes; generated      |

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
(load-theme 'loam t)        ; or 'earthenware, 'ochre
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
and semantic highlighting. The extension contains **Loam**, **Earthenware**
and **Ochre**; pick one under *Preferences: Color Theme*. See
[vscode/README.md](vscode/README.md).

```sh
cd vscode
npx @vscode/vsce package
code --install-extension loam-theme-3.0.0.vsix
```

### Ghostty

Copy the theme into Ghostty's themes folder and select it:

```sh
mkdir -p ~/.config/ghostty/themes
cp ghostty/Loam ghostty/Earthenware ghostty/Ochre ~/.config/ghostty/themes/
echo 'theme = Loam' >> ~/.config/ghostty/config   # or Earthenware, Ochre
```

Reload the config with `cmd+shift+,`.

### iTerm2

Open *Settings → Profiles → Colors → Color Presets… → Import…*, choose
`iterm/Loam.itermcolors` (or `Earthenware`, `Ochre`), then pick it
from the same menu. Or run `open iterm/Loam.itermcolors` to import it.

### Chrome

1. Open `chrome://extensions` and turn on **Developer mode**.
2. Click **Load unpacked** and choose the `chrome/Loam`, `chrome/Earthenware` or `chrome/Ochre` folder.

The window frame and tab strip use the deepest surface, the active tab and
toolbar match the editor background, and the address bar is a raised
input. To go back to the default look, open `chrome://settings/appearance`
and click **Reset to default**.
