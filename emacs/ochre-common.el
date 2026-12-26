;;; ochre-common.el --- Shared faces for the Ochre themes -*- lexical-binding: t; -*-

;; Copyright (C) 2018 by Sunil

;; Author: sunil <sunhick@gmail.com>
;; URL: https://github.com/Sunhick/midnight-theme

;; This file is not part of GNU Emacs.

;;; Commentary:

;; Face definitions shared by every Ochre variant.  Faces are plain data
;; that name palette roles (`bg', `fg', `clay', `sage-tint', ...) instead
;; of colors.  Each variant file (for example ochre-theme.el) holds only a
;; generated palette and calls `ochre-common-apply', so a light variant
;; reuses every face below unchanged.
;;
;; Role names are documented in tools/palette.py.

;;; Code:

(defconst ochre-common-faces
  '(
    ;; Basics
    (default :background bg :foreground fg)
    (cursor :background amber)
    (fringe :background bg :foreground faint)
    (region :background region :extend t)
    (secondary-selection :background slate-tint :extend t)
    (highlight :background bg-raised)
    (hl-line :background bg-hl :extend t)
    (shadow :foreground comment)
    (bold :weight bold :foreground fg-bright)
    (italic :slant italic)
    (minibuffer-prompt :foreground clay :weight bold)
    (link :foreground slate :underline t)
    (link-visited :foreground clay-soft :underline t)
    (error :foreground rose :weight bold)
    (warning :foreground amber :weight bold)
    (success :foreground sage :weight bold)
    (trailing-whitespace :background rose-muted)
    (escape-glyph :foreground copper)
    (homoglyph :foreground copper)
    (nobreak-space :foreground copper :underline t)
    (vertical-border :foreground border)
    (window-divider :foreground border)
    (window-divider-first-pixel :foreground border)
    (window-divider-last-pixel :foreground border)
    (internal-border :background bg-deep)
    (tooltip :background bg-raised :foreground fg)
    (header-line :background bg-hl :foreground fg-dim)
    (fill-column-indicator :foreground bg-raised)
    (separator-line :foreground border :height 0.1)
    (help-key-binding :background bg-raised :foreground amber
                          :box (:line-width -1 :color border))
    (help-argument-name :foreground slate :slant italic)

    ;; Mode line
    (mode-line :background bg-raised :foreground fg
               :box (:line-width 1 :color border))
    (mode-line-active :inherit mode-line)
    (mode-line-inactive :background bg-deep :foreground comment
                        :box (:line-width 1 :color bg-hl))
    (mode-line-buffer-id :foreground amber :weight bold)
    (mode-line-emphasis :foreground clay :weight bold)
    (mode-line-highlight :background region :box (:line-width 1 :color amber-soft))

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
    (line-number-current-line :background bg-hl :foreground amber :weight bold)
    (line-number-major-tick :foreground comment)
    (line-number-minor-tick :foreground guide)

    ;; Syntax
    (font-lock-comment-face :foreground comment-text :slant italic)
    (font-lock-comment-delimiter-face :foreground comment-text :slant italic)
    (font-lock-doc-face :foreground doc-text :slant italic)
    (font-lock-doc-markup-face :foreground copper-soft)
    (font-lock-keyword-face :foreground clay)
    (font-lock-builtin-face :foreground copper)
    (font-lock-function-name-face :foreground moss)
    (font-lock-variable-name-face :foreground slate)
    (font-lock-type-face :foreground amber)
    (font-lock-constant-face :foreground plum)
    (font-lock-string-face :foreground sage)
    (font-lock-preprocessor-face :foreground copper)
    (font-lock-negation-char-face :foreground rose)
    (font-lock-warning-face :foreground amber :weight bold)
    (font-lock-regexp-grouping-backslash :foreground plum-soft)
    (font-lock-regexp-grouping-construct :foreground plum)
    ;; Emacs 29+ tree-sitter faces
    (font-lock-number-face :foreground plum)
    (font-lock-escape-face :foreground copper)
    (font-lock-operator-face :foreground fg-dim)
    (font-lock-bracket-face :foreground fg-dim)
    (font-lock-delimiter-face :foreground fg-dim)
    (font-lock-punctuation-face :foreground fg-dim)
    (font-lock-misc-punctuation-face :foreground fg-dim)
    (font-lock-property-name-face :foreground slate)
    (font-lock-property-use-face :foreground slate)
    (font-lock-function-call-face :foreground moss)
    (font-lock-variable-use-face :foreground fg)

    ;; Emacs Lisp.  Built-in elisp font-lock uses the faces above:
    ;; keywords for special forms, builtin for :keywords, type for
    ;; &optional/&rest, constant for `quoted' symbols in docstrings.
    ;; These cover shorthands, the debugger, and popular elisp packages.
    (elisp-shorthand-font-lock-face :foreground copper :slant italic)
    (edebug-enabled-breakpoint :foreground rose)
    (edebug-disabled-breakpoint :foreground rose-soft)
    (eros-result-overlay-face :background bg-raised :foreground fg-dim
                              :box (:line-width -1 :color border))
    (highlight-quoted-quote :foreground copper)
    (highlight-quoted-symbol :foreground plum)
    (highlight-defined-function-name-face :foreground moss)
    (highlight-defined-builtin-function-name-face :foreground copper)
    (highlight-defined-special-form-name-face :foreground clay)
    (highlight-defined-macro-name-face :foreground copper)
    (highlight-defined-variable-name-face :foreground slate)
    (highlight-defined-face-name-face :foreground amber)
    (highlight-numbers-number :foreground plum)
    (highlight-escape-sequences :foreground copper)
    (elisp-def-face :foreground slate :underline t)
    (lisp-extra-font-lock-backquote :foreground copper :weight bold)
    (lisp-extra-font-lock-quoted :foreground plum)
    (lisp-extra-font-lock-special-variable-name :foreground slate :slant italic)
    (paren-face :foreground guide)
    (parenthesis :foreground guide)

    ;; Markup: tags take the function color and attributes the variable
    ;; color, as Emacs's own sgml/nxml/html modes do; VS Code matches.
    (nxml-element-local-name :foreground moss)
    (nxml-element-prefix :foreground moss-soft)
    (nxml-attribute-local-name :foreground slate)
    (nxml-attribute-prefix :foreground slate-soft)
    (nxml-attribute-value :foreground sage)
    (nxml-tag-delimiter :foreground fg-dim)
    (nxml-entity-ref-name :foreground copper)
    (web-mode-html-tag-face :foreground moss)
    (web-mode-html-tag-bracket-face :foreground fg-dim)
    (web-mode-html-attr-name-face :foreground slate)
    (web-mode-html-attr-value-face :foreground sage)
    (web-mode-html-entity-face :foreground copper)
    (web-mode-css-selector-face :foreground moss)
    (web-mode-css-property-name-face :foreground slate)
    (web-mode-doctype-face :foreground comment)
    (web-mode-function-call-face :foreground fg)
    (css-selector :foreground moss)
    (css-property :foreground slate)
    (c-annotation-face :foreground copper)

    ;; Git commit and rebase buffers (magit)
    (git-commit-summary :foreground amber)
    (git-commit-overlong-summary :foreground rose :weight bold)
    (git-commit-nonempty-second-line :foreground rose :weight bold)
    (git-commit-keyword :foreground clay)
    (git-commit-trailer-token :foreground slate)
    (git-commit-trailer-value :foreground fg)
    (git-commit-comment-heading :foreground amber-soft)
    (git-commit-comment-branch-local :foreground slate)
    (git-commit-comment-branch-remote :foreground sage)
    (git-commit-comment-detached :foreground rose)
    (git-commit-comment-file :foreground fg-dim)
    (git-commit-comment-action :foreground fg-dim :weight bold)
    (git-rebase-action :foreground clay)
    (git-rebase-hash :foreground comment)
    (git-rebase-description :foreground fg)
    (git-rebase-killed-action :foreground comment :strike-through t)
    (git-rebase-comment-hash :foreground comment)
    (git-rebase-comment-heading :foreground amber-soft)

    ;; Search and matching
    (isearch :background amber :foreground bg-deep :weight bold)
    (isearch-fail :background rose-muted :foreground rose-strong)
    (isearch-group-1 :background clay :foreground bg-deep)
    (isearch-group-2 :background sage :foreground bg-deep)
    (lazy-highlight :background amber-muted :foreground amber-strong)
    (match :background slate-muted :foreground slate-strong :weight bold)
    (query-replace :inherit isearch)
    (show-paren-match :background region :foreground amber :weight bold)
    (show-paren-match-expression :background bg-raised)
    (show-paren-mismatch :background rose :foreground bg-deep :weight bold)

    ;; Completion
    (completions-common-part :foreground clay)
    (completions-first-difference :foreground amber :weight bold)
    (completions-annotations :foreground comment :slant italic)
    (company-tooltip :background bg-raised :foreground fg)
    (company-tooltip-selection :background region)
    (company-tooltip-common :foreground clay :weight bold)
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
    (orderless-match-face-0 :foreground amber :weight bold)
    (orderless-match-face-1 :foreground clay :weight bold)
    (orderless-match-face-2 :foreground moss :weight bold)
    (orderless-match-face-3 :foreground sage :weight bold)
    (marginalia-documentation :foreground comment :slant italic)
    (marginalia-key :foreground amber)
    (consult-file :foreground fg)
    (consult-preview-line :background bg-raised :extend t)

    ;; Diff: tint marks the line, muted marks the changed words.
    (diff-added :background sage-tint :foreground sage :extend t)
    (diff-removed :background rose-tint :foreground rose :extend t)
    (diff-changed :background amber-tint :foreground amber :extend t)
    (diff-indicator-added :foreground sage :weight bold)
    (diff-indicator-removed :foreground rose :weight bold)
    (diff-indicator-changed :foreground amber :weight bold)
    (diff-header :background bg-hl :foreground fg-dim)
    (diff-file-header :background bg-raised :foreground fg :weight bold)
    (diff-hunk-header :background clay-tint :foreground clay)
    (diff-refine-added :background sage-muted :foreground sage-strong :weight bold)
    (diff-refine-removed :background rose-muted :foreground rose-strong :weight bold)
    (diff-refine-changed :background amber-muted :foreground amber-strong :weight bold)
    (diff-hl-insert :background sage-soft :foreground sage-soft)
    (diff-hl-delete :background rose-soft :foreground rose-soft)
    (diff-hl-change :background slate-soft :foreground slate-soft)

    ;; Magit
    (magit-section-heading :foreground amber :weight bold)
    (magit-section-highlight :background bg-hl :extend t)
    (magit-branch-local :foreground slate)
    (magit-branch-remote :foreground sage)
    (magit-branch-current :foreground slate :box (:line-width -1 :color slate-soft))
    (magit-tag :foreground amber)
    (magit-hash :foreground comment)
    (magit-dimmed :foreground faint)
    (magit-log-author :foreground plum-soft)
    (magit-log-date :foreground comment)
    (magit-diff-added :background sage-tint :foreground sage-soft :extend t)
    (magit-diff-added-highlight :background sage-tint :foreground sage :extend t)
    (magit-diff-removed :background rose-tint :foreground rose-soft :extend t)
    (magit-diff-removed-highlight :background rose-tint :foreground rose :extend t)
    (magit-diff-context :foreground comment :extend t)
    (magit-diff-context-highlight :background bg-hl :foreground fg-dim :extend t)
    (magit-diff-hunk-heading :background bg-raised :foreground fg-dim :extend t)
    (magit-diff-hunk-heading-highlight :background clay-tint :foreground clay :extend t)
    (magit-diff-file-heading-highlight :background bg-raised :extend t)

    ;; Org
    (org-level-1 :foreground amber :weight bold :height 1.2)
    (org-level-2 :foreground clay :weight bold :height 1.1)
    (org-level-3 :foreground moss :weight bold)
    (org-level-4 :foreground slate)
    (org-level-5 :foreground sage)
    (org-level-6 :foreground copper)
    (org-level-7 :foreground plum)
    (org-level-8 :foreground fg-dim)
    (org-todo :background rose-tint :foreground rose :weight bold)
    (org-done :background sage-tint :foreground sage :weight bold)
    (org-headline-done :foreground comment)
    (org-date :foreground slate :underline t)
    (org-code :foreground plum)
    (org-verbatim :foreground sage)
    (org-quote :background bg-deep :foreground fg-dim :slant italic :extend t)
    (org-block :background bg-deep :extend t)
    (org-block-begin-line :background bg-deep :foreground comment :extend t)
    (org-block-end-line :background bg-deep :foreground comment :extend t)
    (org-table :foreground slate)
    (org-tag :foreground comment)
    (org-link :foreground slate :underline t)
    (org-meta-line :foreground comment)
    (org-document-title :foreground amber :weight bold :height 1.3)
    (org-document-info :foreground fg-dim)
    (org-document-info-keyword :foreground comment)
    (org-agenda-date-today :foreground amber :weight bold)
    (org-scheduled-today :foreground sage)
    (org-upcoming-deadline :foreground plum)

    ;; Markdown
    (markdown-header-face :foreground amber :weight bold)
    (markdown-code-face :background bg-deep :extend t)
    (markdown-inline-code-face :foreground plum)
    (markdown-link-face :foreground slate)
    (markdown-url-face :foreground comment :underline t)
    (markdown-blockquote-face :foreground fg-dim :slant italic)
    (markdown-list-face :foreground clay)
    (markdown-bold-face :foreground fg-bright :weight bold)
    (markdown-italic-face :slant italic)
    (markdown-strike-through-face :foreground comment :strike-through t)

    ;; Diagnostics
    (flycheck-error :underline (:style wave :color rose))
    (flycheck-warning :underline (:style wave :color amber))
    (flycheck-info :underline (:style wave :color slate))
    (flymake-error :underline (:style wave :color rose))
    (flymake-warning :underline (:style wave :color amber))
    (flymake-note :underline (:style wave :color slate))
    (eglot-highlight-symbol-face :background slate-tint)
    (eglot-inlay-hint-face :foreground faint :height 0.9)
    (lsp-face-highlight-textual :background slate-tint)
    (lsp-face-highlight-read :background slate-tint)
    (lsp-face-highlight-write :background amber-tint)

    ;; Whitespace and indentation
    (whitespace-space :foreground border)
    (whitespace-tab :foreground border)
    (whitespace-newline :foreground border)
    (whitespace-trailing :background rose-muted)
    (whitespace-line :background amber-tint)
    (whitespace-indentation :background amber-tint)
    (highlight-indent-guides-character-face :foreground bg-raised)
    (highlight-indent-guides-top-character-face :foreground guide)

    ;; Dired
    (dired-directory :foreground slate :weight bold)
    (dired-symlink :foreground sage)
    (dired-marked :foreground amber :weight bold)
    (dired-flagged :foreground rose :weight bold)
    (dired-header :foreground clay :weight bold)
    (dired-ignored :foreground faint)

    ;; which-key
    (which-key-key-face :foreground amber)
    (which-key-separator-face :foreground faint)
    (which-key-command-description-face :foreground fg)
    (which-key-group-description-face :foreground clay)

    ;; Rainbow delimiters: walks the accent hues around the wheel.
    (rainbow-delimiters-depth-1-face :foreground fg-dim)
    (rainbow-delimiters-depth-2-face :foreground clay)
    (rainbow-delimiters-depth-3-face :foreground copper)
    (rainbow-delimiters-depth-4-face :foreground amber)
    (rainbow-delimiters-depth-5-face :foreground moss)
    (rainbow-delimiters-depth-6-face :foreground sage)
    (rainbow-delimiters-depth-7-face :foreground slate)
    (rainbow-delimiters-depth-8-face :foreground plum)
    (rainbow-delimiters-depth-9-face :foreground fg-dim)
    (rainbow-delimiters-unmatched-face :foreground rose :weight bold)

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

(defconst ochre-common--color-keys
  '(:foreground :background :color :distant-foreground)
  "Face attributes whose values are palette role names.")

(defun ochre-common--resolve (spec palette)
  "Replace palette role names in SPEC with colors from PALETTE.
Only values of `ochre-common--color-keys' are replaced, so symbols
such as `italic' or `wave' pass through.  Signal an error on a role
that PALETTE does not define, so a typo cannot silently drop a color."
  (cond
   ((not (consp spec)) spec)
   ((and (memq (car spec) ochre-common--color-keys)
         (consp (cdr spec)) (symbolp (cadr spec)))
    (let ((color (alist-get (cadr spec) palette)))
      (unless color
        (error "Ochre: unknown palette role `%s'" (cadr spec)))
      (cons (car spec)
            (cons color (ochre-common--resolve (cddr spec) palette)))))
   (t (cons (ochre-common--resolve (car spec) palette)
            (ochre-common--resolve (cdr spec) palette)))))

(defun ochre-common-apply (theme palette)
  "Apply `ochre-common-faces' to THEME using PALETTE.
PALETTE is an alist of (ROLE . \"#RRGGBB\")."
  (let ((class '((class color) (min-colors 89)))
        (color (lambda (role) (alist-get role palette))))
    (apply #'custom-theme-set-faces theme
           (mapcar (lambda (spec)
                     `(,(car spec)
                       ((,class ,(ochre-common--resolve (cdr spec) palette)))))
                   ochre-common-faces))
    (custom-theme-set-variables
     theme
     `(ansi-color-names-vector
       ,(vconcat (mapcar color '(term-black term-red term-green term-yellow
                                  term-blue term-magenta term-cyan term-white)))))))

(provide 'ochre-common)

;;; ochre-common.el ends here
