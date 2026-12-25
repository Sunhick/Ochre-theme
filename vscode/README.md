# Midnight for VS Code

A soft twilight dark theme. The background is a very dark forest green, and
the accents are bright twilight colors that stay easy to read: body text is
12.2:1 against the background, every syntax color is at least 7.6:1, and
comments are 5.5:1.

This is the VS Code port of the
[Midnight Emacs theme](https://github.com/Sunhick/midnight-theme) and uses
the same palette.

![Midnight palette](https://raw.githubusercontent.com/Sunhick/midnight-theme/master/assets/palette.png)

## Syntax colors

| Role                       | Name      | Hex       |
|----------------------------|-----------|-----------|
| Keywords, tags             | `dusk`    | `#C7B2FF` |
| Functions, cursor          | `horizon` | `#FFC77A` |
| Strings                    | `meadow`  | `#B4E89E` |
| Types, classes, regex      | `lagoon`  | `#7FE0DC` |
| Constants, numbers         | `ember`   | `#FFA494` |
| Parameters, properties     | `sky`     | `#A8C4FF` |
| Builtins, decorators, macros | `heather` | `#F0AEDD` |
| Warnings, escapes          | `lantern` | `#FFD36E` |
| Errors, deletions          | `rose`    | `#FF8288` |
| Comments (italic)          | `comment` | `#7F9188` |

Semantic highlighting is on, so language servers (TypeScript, Rust, Go, C#,
Java, Python with Pylance) get type-aware colors.

## Install from source

```sh
cd vscode
npx @vscode/vsce package
code --install-extension midnight-theme-2.0.0.vsix
```

Then pick **Midnight** from *Preferences: Color Theme*.

To try it without installing, open the `vscode` folder in VS Code and press
`F5`. That starts an Extension Development Host with the theme available.
