;;; ochre-theme-common.el --- Shared faces for the Ochre themes -*- lexical-binding: t; -*-

;; Copyright (C) 2018 by Sunil

;; Author: sunil <sunhick@gmail.com>
;; Assisted-by: Claude:claude-opus-5-6
;; URL: https://github.com/Sunhick/Ochre-theme
;; SPDX-License-Identifier: MIT

;; Permission is hereby granted, free of charge, to any person obtaining a copy
;; of this software and associated documentation files (the "Software"), to deal
;; in the Software without restriction, including without limitation the rights
;; to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
;; copies of the Software, and to permit persons to whom the Software is
;; furnished to do so, subject to the following conditions:
;;
;; The above copyright notice and this permission notice shall be included in all
;; copies or substantial portions of the Software.
;;
;; THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
;; IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
;; FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
;; AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
;; LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
;; OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
;; SOFTWARE.

;; This file is not part of GNU Emacs.

;;; Commentary:

;; Face definitions shared by every Ochre variant.  Faces are plain data
;; that name palette roles (`bg', `fg', `ochre', `lichen-tint', ...) instead
;; of colors.  Each variant file (for example ochre-theme.el) holds only a
;; generated palette and calls `ochre-theme-common-apply', so a light variant
;; reuses every face below unchanged.
;;
;; Role names are documented in tools/palette.py.
;;
;; Colors chosen by Sunil.  Code written with Claude Code.

;;; Code:

(defconst ochre-theme-common-faces
  '(
    ;; Basics
    (default :background bg :foreground fg)
    (cursor :background ochre)
    (fringe :background bg :foreground faint)
    (region :background region :extend t)
    (secondary-selection :background woad-tint :extend t)
    (highlight :background bg-raised)
    (hl-line :background bg-hl :extend t)
    (shadow :foreground comment)
    (bold :weight bold :foreground fg-bright)
    (italic :slant italic)
    (minibuffer-prompt :foreground ochre :weight bold)
    (link :foreground woad :underline t)
    (link-visited :foreground madder-soft :underline t)
    (error :foreground cinnabar :weight bold)
    (warning :foreground ochre :weight bold)
    (success :foreground lichen :weight bold)
    (trailing-whitespace :background cinnabar-muted)
    (escape-glyph :foreground sienna)
    (homoglyph :foreground sienna)
    (nobreak-space :foreground sienna :underline t)
    (vertical-border :foreground border)
    (window-divider :foreground border)
    (window-divider-first-pixel :foreground border)
    (window-divider-last-pixel :foreground border)
    (internal-border :background bg-deep)
    (tooltip :background bg-raised :foreground fg)
    (header-line :background bg-hl :foreground fg-dim)
    (fill-column-indicator :foreground bg-raised)
    (separator-line :foreground border :height 0.1)
    (help-key-binding :background bg-raised :foreground woad
                          :box (:line-width -1 :color border))
    (help-argument-name :foreground woad :slant italic)

    ;; Mode line
    (mode-line :background bg-raised :foreground fg
               :box (:line-width 1 :color border))
    (mode-line-active :inherit mode-line)
    (mode-line-inactive :background bg-deep :foreground comment
                        :box (:line-width 1 :color bg-hl))
    (mode-line-buffer-id :foreground ochre :weight bold)
    (mode-line-emphasis :foreground sienna :weight bold)
    (mode-line-highlight :background region :box (:line-width 1 :color ochre-soft))

    ;; Tab bar and tab line
    (tab-bar :background bg-deep :foreground comment)
    (tab-bar-tab :background bg :foreground fg :weight bold
                 :box (:line-width 1 :color border))
    (tab-bar-tab-inactive :background bg-deep :foreground comment)
    (tab-line :background bg-deep :foreground comment)
    (tab-line-tab-current :background bg :foreground fg)
    (tab-line-tab-inactive :background bg-deep :foreground comment)

    ;; Line numbers
    (line-number :background bg :foreground faint)
    (line-number-current-line :background bg-hl :foreground ochre :weight bold)
    (line-number-major-tick :foreground comment)
    (line-number-minor-tick :foreground guide)

    ;; Syntax
    (font-lock-comment-face :foreground comment-text :slant italic)
    (font-lock-comment-delimiter-face :foreground comment-text :slant italic)
    (font-lock-doc-face :foreground doc-text :slant italic)
    (font-lock-doc-markup-face :foreground sienna)
    (font-lock-keyword-face :foreground ochre)
    (font-lock-builtin-face :foreground verdigris)
    (font-lock-function-name-face :foreground verdigris)
    (font-lock-variable-name-face :foreground fg)
    (font-lock-type-face :foreground woad)
    (font-lock-constant-face :foreground madder)
    (font-lock-string-face :foreground lichen)
    (font-lock-preprocessor-face :foreground ochre)
    (font-lock-negation-char-face :foreground fg-dim)
    (font-lock-warning-face :foreground ochre :weight bold)
    (font-lock-regexp-grouping-backslash :foreground sienna)
    (font-lock-regexp-grouping-construct :foreground sienna)
    ;; Emacs 29+ tree-sitter faces
    (font-lock-number-face :foreground madder)
    (font-lock-escape-face :foreground sienna)
    (font-lock-operator-face :foreground fg-dim)
    (font-lock-bracket-face :foreground fg)
    (font-lock-delimiter-face :foreground fg-dim)
    (font-lock-punctuation-face :foreground fg-dim)
    (font-lock-misc-punctuation-face :foreground fg-dim)
    (font-lock-property-name-face :foreground property-text)
    (font-lock-property-use-face :foreground property-text)
    (font-lock-function-call-face :foreground verdigris)
    (font-lock-variable-use-face :foreground fg)

    ;; Emacs Lisp.  Built-in elisp font-lock uses the faces above:
    ;; keywords for special forms, builtin for :keywords, type for
    ;; &optional/&rest, constant for `quoted' symbols in docstrings.
    ;; These cover shorthands, the debugger, and popular elisp packages.
    (elisp-shorthand-font-lock-face :foreground sienna :slant italic)
    (edebug-enabled-breakpoint :foreground cinnabar)
    (edebug-disabled-breakpoint :foreground cinnabar-soft)
    (eros-result-overlay-face :background bg-raised :foreground fg-dim
                              :box (:line-width -1 :color border))
    (highlight-quoted-quote :foreground sienna)
    (highlight-quoted-symbol :foreground madder)
    (highlight-defined-function-name-face :foreground verdigris)
    (highlight-defined-builtin-function-name-face :foreground verdigris)
    (highlight-defined-special-form-name-face :foreground ochre)
    (highlight-defined-macro-name-face :foreground sienna)
    (highlight-defined-variable-name-face :foreground fg)
    (highlight-defined-face-name-face :foreground woad)
    (highlight-numbers-number :foreground madder)
    (highlight-escape-sequences :foreground sienna)
    (elisp-def-face :foreground woad :underline t)
    (lisp-extra-font-lock-backquote :foreground sienna :weight bold)
    (lisp-extra-font-lock-quoted :foreground madder)
    (lisp-extra-font-lock-special-variable-name :foreground fg :slant italic)
    (paren-face :foreground faint)
    (parenthesis :foreground faint)

    ;; Markup: tags take the keyword color and attributes the property
    ;; color, as in VS Code.
    (nxml-element-local-name :foreground ochre)
    (nxml-element-prefix :foreground ochre-soft)
    (nxml-attribute-local-name :foreground property-text)
    (nxml-attribute-prefix :foreground comment)
    (nxml-attribute-value :foreground lichen)
    (nxml-tag-delimiter :foreground ochre)
    (nxml-entity-ref-name :foreground sienna)
    (web-mode-html-tag-face :foreground ochre)
    (web-mode-html-tag-bracket-face :foreground ochre)
    (web-mode-html-attr-name-face :foreground property-text)
    (web-mode-html-attr-value-face :foreground lichen)
    (web-mode-html-entity-face :foreground sienna)
    (web-mode-css-selector-face :foreground ochre)
    (web-mode-css-property-name-face :foreground property-text)
    (web-mode-doctype-face :foreground comment)
    (web-mode-function-call-face :foreground verdigris)
    (css-selector :foreground ochre)
    (css-property :foreground property-text)
    (c-annotation-face :foreground verdigris)

    ;; Git commit and rebase buffers (magit)
    (git-commit-summary :foreground ochre)
    (git-commit-overlong-summary :foreground cinnabar :weight bold)
    (git-commit-nonempty-second-line :foreground cinnabar :weight bold)
    (git-commit-keyword :foreground ochre)
    (git-commit-trailer-token :foreground woad)
    (git-commit-trailer-value :foreground fg)
    (git-commit-comment-heading :foreground ochre-soft)
    (git-commit-comment-branch-local :foreground woad)
    (git-commit-comment-branch-remote :foreground lichen)
    (git-commit-comment-detached :foreground cinnabar)
    (git-commit-comment-file :foreground fg-dim)
    (git-commit-comment-action :foreground fg-dim :weight bold)
    (git-rebase-action :foreground ochre)
    (git-rebase-hash :foreground comment)
    (git-rebase-description :foreground fg)
    (git-rebase-killed-action :foreground comment :strike-through t)
    (git-rebase-comment-hash :foreground comment)
    (git-rebase-comment-heading :foreground ochre-soft)

    ;; Search and matching
    (isearch :background sienna :foreground bg :weight bold)
    (isearch-fail :background cinnabar-muted :foreground cinnabar-strong)
    (isearch-group-1 :background ochre :foreground bg)
    (isearch-group-2 :background lichen :foreground bg)
    (lazy-highlight :background sienna-muted :foreground sienna-strong)
    (match :background sienna-muted :foreground sienna-strong :weight bold)
    (query-replace :inherit isearch)
    (show-paren-match :background verdigris-tint :foreground verdigris :weight bold)
    (show-paren-match-expression :background bg-raised)
    (show-paren-mismatch :background cinnabar :foreground bg :weight bold)

    ;; Completion
    (completions-common-part :foreground sienna)
    (completions-first-difference :foreground ochre :weight bold)
    (completions-annotations :foreground comment :slant italic)
    (company-tooltip :background bg-raised :foreground fg)
    (company-tooltip-selection :background region)
    (company-tooltip-common :foreground sienna :weight bold)
    (company-tooltip-annotation :foreground comment)
    (company-scrollbar-bg :background bg-hl)
    (company-scrollbar-fg :background guide)
    (company-tooltip-scrollbar-track :background bg-hl)
    (company-tooltip-scrollbar-thumb :background guide)
    (company-preview-common :foreground comment)
    (corfu-default :background bg-raised :foreground fg)
    (corfu-current :background region :foreground fg-bright)
    (corfu-border :background border)
    (corfu-bar :background guide)
    (vertico-current :background region :extend t)
    (orderless-match-face-0 :foreground sienna :weight bold)
    (orderless-match-face-1 :foreground ochre :weight bold)
    (orderless-match-face-2 :foreground madder :weight bold)
    (orderless-match-face-3 :foreground lichen :weight bold)
    (marginalia-documentation :foreground comment :slant italic)
    (marginalia-key :foreground ochre)
    (consult-file :foreground fg)
    (consult-preview-line :background bg-raised :extend t)

    ;; Diff: tint marks the line, muted marks the changed words.
    (diff-added :background lichen-tint :foreground lichen :extend t)
    (diff-removed :background cinnabar-tint :foreground cinnabar :extend t)
    (diff-changed :background ochre-tint :foreground ochre :extend t)
    (diff-indicator-added :foreground lichen :weight bold)
    (diff-indicator-removed :foreground cinnabar :weight bold)
    (diff-indicator-changed :foreground ochre :weight bold)
    (diff-header :background bg-hl :foreground fg-dim)
    (diff-file-header :background bg-raised :foreground fg :weight bold)
    (diff-hunk-header :background bg-raised :foreground fg-dim)
    (diff-refine-added :background lichen-muted :foreground lichen-strong :weight bold)
    (diff-refine-removed :background cinnabar-muted :foreground cinnabar-strong :weight bold)
    (diff-refine-changed :background ochre-muted :foreground ochre-strong :weight bold)
    (diff-hl-insert :background lichen-soft :foreground lichen-soft)
    (diff-hl-delete :background cinnabar-soft :foreground cinnabar-soft)
    (diff-hl-change :background ochre-soft :foreground ochre-soft)

    ;; Magit
    (magit-section-heading :foreground ochre :weight bold)
    (magit-section-highlight :background bg-hl :extend t)
    (magit-branch-local :foreground woad)
    (magit-branch-remote :foreground lichen)
    (magit-branch-current :foreground woad :box (:line-width -1 :color woad-soft))
    (magit-tag :foreground ochre)
    (magit-hash :foreground comment)
    (magit-dimmed :foreground faint)
    (magit-log-author :foreground madder-soft)
    (magit-log-date :foreground comment)
    (magit-diff-added :background lichen-tint :foreground lichen :extend t)
    (magit-diff-added-highlight :background lichen-tint :foreground lichen :extend t)
    (magit-diff-removed :background cinnabar-tint :foreground cinnabar :extend t)
    (magit-diff-removed-highlight :background cinnabar-tint :foreground cinnabar :extend t)
    (magit-diff-context :foreground comment :extend t)
    (magit-diff-context-highlight :background bg-hl :foreground fg-dim :extend t)
    (magit-diff-hunk-heading :background bg-raised :foreground fg-dim :extend t)
    (magit-diff-hunk-heading-highlight :background region :foreground fg :extend t)
    (magit-diff-file-heading-highlight :background bg-raised :extend t)

    ;; Org
    (org-level-1 :foreground ochre :weight bold :height 1.2)
    (org-level-2 :foreground ochre :weight bold :height 1.1)
    (org-level-3 :foreground ochre :weight bold)
    (org-level-4 :foreground ochre)
    (org-level-5 :foreground ochre-soft :weight bold)
    (org-level-6 :foreground ochre-soft)
    (org-level-7 :foreground ochre-soft)
    (org-level-8 :foreground ochre-soft)
    (org-todo :background cinnabar-tint :foreground cinnabar :weight bold)
    (org-done :background lichen-tint :foreground lichen :weight bold)
    (org-headline-done :foreground comment)
    (org-date :foreground woad :underline t)
    (org-code :foreground lichen)
    (org-verbatim :foreground lichen)
    (org-quote :background bg-deep :foreground fg-dim :slant italic :extend t)
    (org-block :background bg-deep :extend t)
    (org-block-begin-line :background bg-deep :foreground comment :extend t)
    (org-block-end-line :background bg-deep :foreground comment :extend t)
    (org-table :foreground woad)
    (org-tag :foreground comment)
    (org-link :foreground woad :underline t)
    (org-meta-line :foreground comment)
    (org-document-title :foreground ochre :weight bold :height 1.3)
    (org-document-info :foreground fg-dim)
    (org-document-info-keyword :foreground comment)
    (org-agenda-date-today :foreground ochre :weight bold)
    (org-scheduled-today :foreground lichen)
    (org-upcoming-deadline :foreground madder)

    ;; Markdown
    (markdown-header-face :foreground ochre :weight bold)
    (markdown-code-face :background bg-deep :extend t)
    (markdown-inline-code-face :foreground lichen)
    (markdown-link-face :foreground woad)
    (markdown-url-face :foreground comment :underline t)
    (markdown-blockquote-face :foreground fg-dim :slant italic)
    (markdown-list-face :foreground ochre)
    (markdown-bold-face :foreground sienna :weight bold)
    (markdown-italic-face :foreground fg :slant italic)
    (markdown-strike-through-face :foreground comment :strike-through t)

    ;; Diagnostics
    (flycheck-error :underline (:style wave :color cinnabar))
    (flycheck-warning :underline (:style wave :color ochre))
    (flycheck-info :underline (:style wave :color woad))
    (flymake-error :underline (:style wave :color cinnabar))
    (flymake-warning :underline (:style wave :color ochre))
    (flymake-note :underline (:style wave :color woad))
    (eglot-highlight-symbol-face :background woad-tint)
    (eglot-inlay-hint-face :foreground faint :height 0.9)
    (lsp-face-highlight-textual :background woad-tint)
    (lsp-face-highlight-read :background woad-tint)
    (lsp-face-highlight-write :background ochre-tint)

    ;; Whitespace and indentation
    (whitespace-space :foreground border)
    (whitespace-tab :foreground border)
    (whitespace-newline :foreground border)
    (whitespace-trailing :background cinnabar-muted)
    (whitespace-line :background ochre-tint)
    (whitespace-indentation :background ochre-tint)
    (highlight-indent-guides-character-face :foreground bg-raised)
    (highlight-indent-guides-top-character-face :foreground guide)

    ;; Dired
    (dired-directory :foreground woad :weight bold)
    (dired-symlink :foreground lichen)
    (dired-marked :foreground ochre :weight bold)
    (dired-flagged :foreground cinnabar :weight bold)
    (dired-header :foreground sienna :weight bold)
    (dired-ignored :foreground faint)

    ;; which-key
    (which-key-key-face :foreground ochre)
    (which-key-separator-face :foreground faint)
    (which-key-command-description-face :foreground fg)
    (which-key-group-description-face :foreground sienna)

    ;; Rainbow delimiters: walks the accent hues around the wheel.
    (rainbow-delimiters-depth-1-face :foreground fg-dim)
    (rainbow-delimiters-depth-2-face :foreground ochre)
    (rainbow-delimiters-depth-3-face :foreground sienna)
    (rainbow-delimiters-depth-4-face :foreground woad)
    (rainbow-delimiters-depth-5-face :foreground verdigris)
    (rainbow-delimiters-depth-6-face :foreground lichen)
    (rainbow-delimiters-depth-7-face :foreground madder)
    (rainbow-delimiters-depth-8-face :foreground cinnabar-soft)
    (rainbow-delimiters-depth-9-face :foreground fg-dim)
    (rainbow-delimiters-unmatched-face :foreground cinnabar :weight bold)

    ;; ANSI colors (Emacs 28+), from the shared term-* roles.
    (ansi-color-black :background term-black :foreground term-black)
    (ansi-color-red :background term-red :foreground term-red)
    (ansi-color-green :background term-green :foreground term-green)
    (ansi-color-yellow :background term-yellow :foreground term-yellow)
    (ansi-color-blue :background term-blue :foreground term-blue)
    (ansi-color-magenta :background term-magenta :foreground term-magenta)
    (ansi-color-cyan :background term-cyan :foreground term-cyan)
    (ansi-color-white :background term-white :foreground term-white)
    (ansi-color-bright-black :background term-bright-black :foreground term-bright-black)
    (ansi-color-bright-red :background term-bright-red :foreground term-bright-red)
    (ansi-color-bright-green :background term-bright-green :foreground term-bright-green)
    (ansi-color-bright-yellow :background term-bright-yellow :foreground term-bright-yellow)
    (ansi-color-bright-blue :background term-bright-blue :foreground term-bright-blue)
    (ansi-color-bright-magenta :background term-bright-magenta :foreground term-bright-magenta)
    (ansi-color-bright-cyan :background term-bright-cyan :foreground term-bright-cyan)
    (ansi-color-bright-white :background term-bright-white :foreground term-bright-white))
  "Face specs as (FACE . PLIST); color values name palette roles.")

(defconst ochre-theme-common--color-keys
  '(:foreground :background :color :distant-foreground)
  "Face attributes whose values are palette role names.")

(defun ochre-theme-common--resolve (spec palette)
  "Replace palette role names in SPEC with colors from PALETTE.
Only values of `ochre-theme-common--color-keys' are replaced, so symbols
such as `italic' or `wave' pass through.  Signal an error on a role
that PALETTE does not define, so a typo cannot silently drop a color."
  (cond
   ((not (consp spec)) spec)
   ((and (memq (car spec) ochre-theme-common--color-keys)
         (consp (cdr spec)) (symbolp (cadr spec)))
    (let ((color (alist-get (cadr spec) palette)))
      (unless color
        (error "Ochre: unknown palette role `%s'" (cadr spec)))
      (cons (car spec)
            (cons color (ochre-theme-common--resolve (cddr spec) palette)))))
   (t (cons (ochre-theme-common--resolve (car spec) palette)
            (ochre-theme-common--resolve (cdr spec) palette)))))

(defun ochre-theme-common-apply (theme palette)
  "Apply `ochre-theme-common-faces' to THEME using PALETTE.
PALETTE is an alist of (ROLE . \"#RRGGBB\")."
  (let ((class '((class color) (min-colors 89)))
        (color (lambda (role) (alist-get role palette))))
    (apply #'custom-theme-set-faces theme
           (mapcar (lambda (spec)
                     `(,(car spec)
                       ((,class ,(ochre-theme-common--resolve (cdr spec) palette)))))
                   ochre-theme-common-faces))
    (custom-theme-set-variables
     theme
     `(ansi-color-names-vector
       ,(vconcat (mapcar color '(term-black term-red term-green term-yellow
                                  term-blue term-magenta term-cyan term-white)))))))

(provide 'ochre-theme-common)

;;; ochre-theme-common.el ends here
