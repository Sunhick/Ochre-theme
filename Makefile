# Ochre theme: generate, check and bundle every port.
#
#   make            show this help
#   make build      regenerate every port from tools/variants.py
#   make check      run the consistency checks
#   make dist       build, check and write all release bundles to dist/
#   make vsix       VS Code extension (.vsix)
#   make chrome     Chrome theme (.zip, the Web Store upload format)
#   make emacs      Emacs theme (.tar.gz) after a warning-free byte-compile
#   make terminals  Ghostty theme and iTerm2 preset
#   make screens    re-render the README screenshots
#   make install-vscode   install the .vsix into VS Code
#   make clean      remove dist/ and build leftovers
#
# Override tools if needed, e.g. `make NPX=~/.nvm/versions/node/v22.14.0/bin/npx vsix`
# (NPM likewise for `make screens`).

PYTHON ?= python3
NPX    ?= npx
NPM    ?= npm
EMACS  ?= emacs
CODE   ?= code

NAME    := ochre-theme
VERSION := $(shell $(PYTHON) -c "import json; print(json.load(open('vscode/package.json'))['version'])")
DIST    := dist
VSIX    := $(DIST)/$(NAME)-$(VERSION).vsix

.DEFAULT_GOAL := help
.PHONY: help build check dist vsix chrome emacs terminals screens install-vscode clean

help:
	@sed -n 's/^#   make/  make/p' $(MAKEFILE_LIST)

build:
	$(PYTHON) tools/build.py

check: build
	$(PYTHON) tools/check.py

vsix: check
	@mkdir -p $(DIST)
	cd vscode && $(NPX) -y @vscode/vsce package --out ../$(VSIX)
	@echo "wrote $(VSIX)"

chrome: check
	@mkdir -p $(DIST)
	rm -f $(DIST)/$(NAME)-chrome-$(VERSION).zip
	cd chrome/Ochre && zip -qr ../../$(DIST)/$(NAME)-chrome-$(VERSION).zip .
	@echo "wrote $(DIST)/$(NAME)-chrome-$(VERSION).zip"

emacs: check
	@mkdir -p $(DIST)
	$(EMACS) --batch -L emacs \
	  --eval "(setq byte-compile-error-on-warn t)" \
	  -f batch-byte-compile emacs/ochre-common.el emacs/ochre-theme.el
	rm -f emacs/*.elc
	tar -czf $(DIST)/$(NAME)-emacs-$(VERSION).tar.gz -C emacs ochre-common.el ochre-theme.el
	@echo "wrote $(DIST)/$(NAME)-emacs-$(VERSION).tar.gz"

terminals: check
	@mkdir -p $(DIST)
	cp ghostty/Ochre $(DIST)/Ochre.ghostty
	cp iterm/Ochre.itermcolors $(DIST)/Ochre.itermcolors
	@echo "wrote $(DIST)/Ochre.ghostty and $(DIST)/Ochre.itermcolors"

dist: vsix chrome emacs terminals
	@ls -1 $(DIST)

screens: build
	cd tools/screens && $(NPM) install --silent && $(PYTHON) render.py

install-vscode: vsix
	$(CODE) --install-extension $(VSIX) --force

clean:
	rm -rf $(DIST) emacs/*.elc vscode/*.vsix
	find tools -name __pycache__ -type d -prune -exec rm -rf {} +
