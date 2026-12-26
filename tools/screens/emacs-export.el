;;; emacs-export.el --- Export themed Emacs buffer colors as JSON -*- lexical-binding: t; -*-

;; Run by tools/screens/render.py inside an Emacs daemon:
;;
;;   emacs -Q --fg-daemon=NAME -l emacs-export.el THEME-DIR THEME SAMPLE OUT
;;
;; Loads THEME, fontifies SAMPLE in an invisible GUI frame, and writes OUT:
;; the text as runs of (text, foreground, bold, italic) per line, plus the
;; colors Emacs itself uses for the window chrome.  Every color comes from
;; Emacs's realized faces, so the render matches what Emacs draws.

;;; Code:

(require 'json)
(require 'hl-line)
(require 'paren)

(defun ochre-screens--attr (face attr)
  "Realized ATTR of FACE on the selected frame, or nil."
  (let ((v (face-attribute face attr nil t)))
    (unless (memq v '(unspecified nil)) v)))

(defun ochre-screens--color (face attr)
  (let ((v (ochre-screens--attr face attr)))
    (and (stringp v) (upcase (apply #'format "#%02X%02X%02X"
                                   (mapcar (lambda (c) (/ c 257))
                                           (color-values v)))))))

(defun ochre-screens--faces-at (pos)
  (let ((f (get-char-property pos 'face)))
    (if (listp f) f (list f))))

(defun ochre-screens--style (pos attr value)
  "Non-nil if any face at POS has ATTR set to one of VALUE."
  (seq-some (lambda (f)
              (and (facep f) (memq (ochre-screens--attr f attr) value)))
            (ochre-screens--faces-at pos)))

(defun ochre-screens--runs ()
  "Lines of the current buffer as lists of [text fg bold italic]."
  (let (lines)
    (goto-char (point-min))
    (while (not (eobp))
      (let ((eol (line-end-position)) runs)
        (while (< (point) eol)
          (let* ((start (point))
                 (next (min eol (next-single-char-property-change start 'face)))
                 (fg (save-excursion
                       (goto-char start)
                       (let ((c (foreground-color-at-point)))
                         (and c (upcase (apply #'format "#%02X%02X%02X"
                                               (mapcar (lambda (x) (/ x 257))
                                                       (color-values c)))))))))
            (push (vector (buffer-substring-no-properties start next) fg
                          (and (ochre-screens--style start :weight '(bold semi-bold)) t)
                          (and (ochre-screens--style start :slant '(italic oblique)) t))
                  runs)
            (goto-char next)))
        (push (vconcat (nreverse runs)) lines)
        (forward-line 1)))
    (vconcat (nreverse lines))))

(condition-case err
(let* ((args command-line-args-left)
       (theme-dir (nth 0 args))
       (theme (intern (nth 1 args)))
       (sample (nth 2 args))
       (out (nth 3 args)))
  (add-to-list 'custom-theme-load-path theme-dir)
  (load-theme theme t)
  (let ((frame (make-frame '((visibility . nil) (window-system . ns)))))
    (with-selected-frame frame
      (with-temp-buffer
        (insert-file-contents sample)
        (let ((buffer-file-name sample))
          (set-auto-mode))
        (font-lock-ensure)
        (let* ((c #'ochre-screens--color)
               (data
                `((lines . ,(ochre-screens--runs))
                  (mode . ,(format-mode-line mode-name))
                  (file . ,(file-name-nondirectory sample))
                  (colors
                   . ((bg . ,(funcall c 'default :background))
                      (fg . ,(funcall c 'default :foreground))
                      (hl-line . ,(funcall c 'hl-line :background))
                      (region . ,(funcall c 'region :background))
                      (cursor . ,(funcall c 'cursor :background))
                      (fringe . ,(funcall c 'fringe :background))
                      (line-number . ,(funcall c 'line-number :foreground))
                      (line-number-current . ,(funcall c 'line-number-current-line :foreground))
                      (line-number-current-bg . ,(funcall c 'line-number-current-line :background))
                      (mode-line-bg . ,(funcall c 'mode-line :background))
                      (mode-line-fg . ,(funcall c 'mode-line :foreground))
                      (mode-line-border . ,(let ((b (ochre-screens--attr 'mode-line :box)))
                                             (and (consp b) (plist-get b :color)
                                                  (upcase (apply #'format "#%02X%02X%02X"
                                                                 (mapcar (lambda (x) (/ x 257))
                                                                         (color-values (plist-get b :color))))))))
                      (buffer-id . ,(funcall c 'mode-line-buffer-id :foreground))
                      (mode-line-emphasis . ,(funcall c 'mode-line-emphasis :foreground))
                      (inactive-bg . ,(funcall c 'mode-line-inactive :background))
                      (inactive-fg . ,(funcall c 'mode-line-inactive :foreground))
                      (prompt . ,(funcall c 'minibuffer-prompt :foreground))
                      (shadow . ,(funcall c 'shadow :foreground))
                      (border . ,(funcall c 'vertical-border :foreground))
                      (paren-bg . ,(funcall c 'show-paren-match :background))
                      (paren-fg . ,(funcall c 'show-paren-match :foreground)))))))
          (with-temp-file out
            (insert (json-encode data))))))))
  (error
   (with-temp-file (concat (nth 3 command-line-args-left) ".error")
     (insert (format "%S" err)))
   (kill-emacs 2)))
(kill-emacs 0)

;;; emacs-export.el ends here
