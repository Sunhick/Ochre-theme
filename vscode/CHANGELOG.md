# Changelog

## Unreleased

- Ochre Light: a softer, deeper page in raw ochre, with deeper text colors to
  match. It gives off about 40% less blue light than before.
- Selected text is slate instead of a gold tint, as in Emacs and Ghostty.
- Ochre and Ochre Dim: a brighter selection, easier to see on the current line.
- Search matches are sienna everywhere, including lists and suggestions.
- The tab strip uses the darkest surface, so the active tab stands out more.
- Built-in types are woad in every language, including Go, Rust, Java, C, C#
  and PHP, where they looked like keywords.
- JavaScript and TypeScript `const` names are plain text, not the number color.
- YAML keys are quiet like JSON keys, so values stand out.
- Operator symbols such as `!` and `&&` are dim in every language.
- CSS units and hex colors match numbers, and code inside template strings is
  colored as code.
- HTML entities are sienna like other escapes, `<!DOCTYPE>` is gray, inline
  code is lichen in hovers too, and Rust macros keep their color when a
  language server is running.
- Emacs: Org headings are all ochre, as in Markdown, and diff section lines
  are dim.
- Comments are a little quieter and doc comments a little brighter, so both
  stand apart from operators, with or without a language server.
- Stronger search match fills in Ochre and Ochre Dim.
- The places that change a variable are marked in ochre, and the places that
  read it in woad.
- Emacs: sienna search matches, ochre marks for changed lines and a verdigris
  matching bracket, as in VS Code.
- Ochre and Ochre Dim: sienna and cinnabar are easier to tell apart with
  red-green color blindness, so search matches don't look like errors.
- Ochre Light: the terminal's white, bright white and bright black are
  distinct and readable.
- Ochre Dim: escapes and macros no longer look like comments.
- Ochre Light: the selection, list hover and changed-line backgrounds are
  easier to see.
- Ochre Light: a redder sienna, easier to tell from ochre.
- Ochre Light: warmer diff, search and highlight fills that sit in the page
  instead of cool pastels, grays that match the page, and keywords that stand
  further from operators.
- Ochre and Ochre Dim: more golden body text and a drier, yellower lichen for
  strings, so the palette is more its own.
- Ochre and Ochre Dim: ochre leads more clearly. Cinnabar is an earthy orange-red,
  madder a dusty rose instead of pink, and verdigris a little quieter.
- Ochre Dim is now clearly darker than Ochre: a deeper green slate, with each
  pigment darker and a little less saturated.
- Ochre and Ochre Dim: deleted lines in diffs are red instead of gray-brown.
- Ochre Pages: sites that are already dark keep their own colors. Only light
  sites that Chrome darkens get the slate.
- Errors are easier to tell from numbers and from escapes in all three themes.
- Ochre: borders stand apart from the selection.
- Ochre Dim: line numbers are grayer, to stand apart from comments.
- Emacs: popups and the mode line are a step above the current line.

## 3.1.1

- Extension icon.
- Emacs: packaged for MELPA, MIT-licensed throughout, and requires Emacs 27.1.

## 3.1.0

- New palette of mineral and plant pigments, with new roles: ochre gold for
  keywords and the interface, verdigris for functions, lichen for strings,
  woad for types, madder for numbers, sienna for escapes and cinnabar for
  errors.
- New **Ochre Light** theme for daytime: the same pigments on a buff page.
- New **Ochre Dim** theme for very dark rooms: Ochre with softer text.
- Ochre: a green slate background (`#1A231D`) instead of olive-gray.
- Ochre: brighter comments, line numbers and inactive labels.
- Less blue light: warmer text and page colors and grayer blues.
- Accessibility: text keeps 4.5:1 contrast on selections, search matches
  and diffs; line numbers reach 4.5:1; focus outlines and input borders 3:1.
- Debug, testing, symbol and chart icons, menus, notifications and the merge
  editor use the palette instead of VS Code's default blues and yellows.
- Ochre: softer, more golden text and grays, to avoid glare and blue light at night.
- Colors for diffs, git commits, doc comments, docstrings, Markdown lists,
  quotes and links, config keys and CSS selectors.
- Terminal black is visible on the terminal background.

## 3.0.1

- Darker Ochre background (editor `#292926`).
- Makefile bundles and GitHub Actions CI and release workflows.

## 3.0.0

- A single theme, **Ochre**: the Ochre & Basalt palette with its surfaces
  washed out to a softer olive-gray; text and accents as given.
- Extension renamed to `ochre-theme`; theme file `themes/ochre-color-theme.json`.
- Ports for Emacs, Ghostty, iTerm2 and Chrome from the same colors.

## 2.0.0

- First VS Code release, using the same palette as the Emacs theme.
