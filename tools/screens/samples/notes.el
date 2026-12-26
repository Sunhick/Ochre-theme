;;; notes.el --- Quick capture for daily notes -*- lexical-binding: t; -*-

;;; Commentary:

;; Append timestamped notes to a file per day.

;;; Code:

(require 'subr-x)

(defgroup notes nil
  "Daily notes."
  :group 'convenience)

(defcustom notes-directory (expand-file-name "notes" user-emacs-directory)
  "Directory that holds one file per day."
  :type 'directory)

(defvar notes--count 0
  "Number of notes captured this session.")

(defun notes-file (&optional date)
  "Return the note file for DATE, today by default."
  (let ((day (format-time-string "%Y-%m-%d" date)))
    (expand-file-name (concat day ".org") notes-directory)))

(defun notes-capture (text &optional tags)
  "Append TEXT with optional TAGS to today's file."
  (interactive "sNote: ")
  (when (string-empty-p (string-trim text))
    (user-error "Empty note"))
  (with-temp-buffer
    (insert (format "* %s %s\n" (format-time-string "%H:%M") text))
    (when tags (insert (format ":tags: %s\n" (string-join tags " "))))
    (append-to-file (point-min) (point-max) (notes-file)))
  (setq notes--count (1+ notes--count))
  (message "Saved note %d" notes--count))

(provide 'notes)
;;; notes.el ends here
