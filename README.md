### Midnight theme

A soft twilight dark theme for Emacs. The background is a very dark forest green,
like the last light over a woodland, and the accents are bright twilight
colors: violet, amber horizon, spring meadow, teal lagoon, and coral embers.

The palette avoids pure black, pure white, and neon colors, so long sessions
stay comfortable. Contrast is still high enough that every character is easy
to read: body text is 12.2:1 against the background, every syntax color is at
least 7.6:1, and comments sit at 5.5:1 so they recede without fading away.

![](https://github.com/Sunhick/dotfiles/blob/misc/screenshots/midnight/emacs-0.png)
![](https://github.com/Sunhick/dotfiles/blob/misc/screenshots/midnight/emacs-1.png)
![](https://github.com/Sunhick/dotfiles/blob/misc/screenshots/midnight/emacs-2.png)

### Color palette

![Midnight palette](assets/palette.svg)

Contrast ratios are WCAG 2 ratios against `bg` (`#0F1714`).

#### Backgrounds

| Name        | Hex       | Used for                           |
| ----------- | --------- | ---------------------------------- |
| `bg-deep`   | `#0A110E` | Code blocks, inactive mode line    |
| `bg`        | `#0F1714` | Main background                    |
| `bg-hl`     | `#16201C` | Current line, header line          |
| `bg-raised` | `#1D2A25` | Mode line, popups, tooltips        |
| `region`    | `#283A33` | Selection, matching paren          |
| `border`    | `#344A41` | Window borders, whitespace markers |

#### Foregrounds

| Name      | Hex       | Contrast | Used for                        |
| --------- | --------- | -------- | ------------------------------- |
| `fg`      | `#CCD6D0` | 12.2:1   | Body text                       |
| `fg-dim`  | `#A3B2AA` | 8.2:1    | Docstrings, operators, brackets |
| `comment` | `#7F9188` | 5.5:1    | Comments (italic)               |
| `faint`   | `#5A6B63` | 3.2:1    | Line numbers, fringe            |

#### Accents

| Name      | Hex       | Contrast | Used for                         |
| --------- | --------- | -------- | -------------------------------- |
| `dusk`    | `#C7B2FF` | 9.7:1    | Keywords, prompts                |
| `horizon` | `#FFC77A` | 11.9:1   | Function names, cursor, headings |
| `meadow`  | `#B4E89E` | 13.0:1   | Strings, diff additions          |
| `lagoon`  | `#7FE0DC` | 11.8:1   | Types                            |
| `ember`   | `#FFA494` | 9.5:1    | Constants, numbers               |
| `sky`     | `#A8C4FF` | 10.4:1   | Variables, links, properties     |
| `heather` | `#F0AEDD` | 10.2:1   | Builtins, preprocessor           |
| `lantern` | `#FFD36E` | 12.8:1   | Warnings, escapes                |
| `rose`    | `#FF8288` | 7.6:1    | Errors, diff removals            |

### Supported packages

Built-in faces, tree-sitter font-lock (Emacs 29+), line numbers, isearch,
show-paren, diff, dired, whitespace, org, markdown, magit, company, vertico,
orderless, flycheck, flymake, and rainbow-delimiters.

### Install (Emacs)

```elisp
(add-to-list 'custom-theme-load-path "/path/to/midnight-theme")
(load-theme 'midnight t)
```

### VS Code

The `vscode/` folder holds a VS Code port that uses the same palette. See
[vscode/README.md](vscode/README.md) to build and install it.

```sh
cd vscode
npx @vscode/vsce package
code --install-extension midnight-theme-2.0.0.vsix
```
