"""VS Code color theme generator.

Everything here is written against palette roles (tools/palette.py), so the
same rules produce every variant.  Syntax rules come in two layers: shared
roles first, then per-language rules that map each grammar's own scope
names back onto those roles.
"""

from palette import TERMINAL

# --- VS Code: workbench ----------------------------------------------------

def workbench(p):
    g = p.get

    def alpha(name, a):
        return p[name] + a

    c = {
        # Base
        "foreground": g("fg"), "descriptionForeground": g("fg-dim"),
        "disabledForeground": g("faint"), "errorForeground": g("rose"),
        "focusBorder": g("amber-soft"), "contrastBorder": "#00000000",
        "widget.shadow": "#00000066", "widget.border": g("border"),
        "selection.background": alpha("amber", "50"),
        "icon.foreground": g("fg-dim"),
        "textLink.foreground": g("slate"), "textLink.activeForeground": g("slate-strong"),
        "textPreformat.foreground": g("plum"), "textPreformat.background": g("bg-raised"),
        "textBlockQuote.background": g("bg-hl"), "textBlockQuote.border": g("border"),
        "textCodeBlock.background": g("bg-deep"), "textSeparator.foreground": g("border"),
        "sash.hoverBorder": g("amber-soft"), "progressBar.background": g("amber"),
        "scrollbar.shadow": "#00000066",
        "scrollbarSlider.background": alpha("guide", "66"),
        "scrollbarSlider.hoverBackground": alpha("guide", "AA"),
        "scrollbarSlider.activeBackground": g("guide"),

        # Editor
        "editor.background": g("bg"), "editor.foreground": g("fg"),
        "editorCursor.foreground": g("amber"), "editorCursor.background": g("bg-deep"),
        "editor.lineHighlightBackground": g("bg-hl"), "editor.lineHighlightBorder": "#00000000",
        "editor.selectionBackground": g("region"),
        "editor.selectionForeground": g("fg-bright"),
        "editor.inactiveSelectionBackground": alpha("region", "99"),
        "editor.selectionHighlightBackground": alpha("slate", "22"),
        "editor.selectionHighlightBorder": alpha("slate", "44"),
        "editor.wordHighlightBackground": alpha("slate", "22"),
        "editor.wordHighlightStrongBackground": alpha("amber", "22"),
        "editor.wordHighlightTextBackground": alpha("slate", "22"),
        "editor.findMatchBackground": g("amber-muted"),
        "editor.findMatchBorder": g("amber"),
        "editor.findMatchHighlightBackground": alpha("amber", "2E"),
        "editor.findRangeHighlightBackground": alpha("bg-raised", "99"),
        "editor.rangeHighlightBackground": alpha("bg-raised", "80"),
        "editor.hoverHighlightBackground": alpha("slate", "22"),
        "editor.linkedEditingBackground": alpha("sage", "22"),
        "editor.foldBackground": alpha("bg-raised", "80"),
        "editor.snippetTabstopHighlightBackground": alpha("slate", "22"),
        "editorLineNumber.foreground": g("faint"),
        "editorLineNumber.activeForeground": g("amber"),
        "editorLineNumber.dimmedForeground": g("guide"),
        "editorIndentGuide.background1": g("bg-raised"),
        "editorIndentGuide.activeBackground1": g("guide"),
        "editorWhitespace.foreground": g("border"),
        "editorRuler.foreground": g("bg-raised"),
        "editorBracketMatch.background": g("region"),
        "editorBracketMatch.border": g("amber-soft"),
        "editorBracketHighlight.foreground1": g("fg-dim"),
        "editorBracketHighlight.foreground2": g("clay"),
        "editorBracketHighlight.foreground3": g("copper"),
        "editorBracketHighlight.foreground4": g("amber"),
        "editorBracketHighlight.foreground5": g("moss"),
        "editorBracketHighlight.foreground6": g("slate"),
        "editorBracketHighlight.unexpectedBracket.foreground": g("rose"),
        "editorBracketPairGuide.activeBackground1": g("clay-soft"),
        "editorBracketPairGuide.activeBackground2": g("copper-soft"),
        "editorBracketPairGuide.activeBackground3": g("moss-soft"),
        "editorCodeLens.foreground": g("comment"),
        "editorLink.activeForeground": g("slate"),
        "editorLightBulb.foreground": g("amber"),
        "editorLightBulbAutoFix.foreground": g("sage"),
        "editorInlayHint.foreground": g("comment"),
        "editorInlayHint.background": alpha("bg-raised", "99"),
        "editorInlayHint.typeForeground": g("amber-soft"),
        "editorInlayHint.parameterForeground": g("slate-soft"),
        "editorGhostText.foreground": g("faint"),
        "editorUnnecessaryCode.opacity": "#000000AA",
        "editorError.foreground": g("rose"), "editorWarning.foreground": g("amber"),
        "editorInfo.foreground": g("slate"), "editorHint.foreground": g("sage"),
        "problemsErrorIcon.foreground": g("rose"),
        "problemsWarningIcon.foreground": g("amber"),
        "problemsInfoIcon.foreground": g("slate"),
        "editorGutter.background": g("bg"),
        "editorGutter.addedBackground": g("sage-soft"),
        "editorGutter.modifiedBackground": g("slate-soft"),
        "editorGutter.deletedBackground": g("rose-soft"),
        "editorGutter.foldingControlForeground": g("comment"),
        "editorOverviewRuler.border": "#00000000",
        "editorOverviewRuler.errorForeground": g("rose"),
        "editorOverviewRuler.warningForeground": g("amber"),
        "editorOverviewRuler.infoForeground": g("slate"),
        "editorOverviewRuler.findMatchForeground": g("amber-soft"),
        "editorOverviewRuler.selectionHighlightForeground": g("slate-soft"),
        "editorOverviewRuler.addedForeground": g("sage-soft"),
        "editorOverviewRuler.modifiedForeground": g("slate-soft"),
        "editorOverviewRuler.deletedForeground": g("rose-soft"),
        "editorWidget.background": g("bg-raised"), "editorWidget.foreground": g("fg"),
        "editorWidget.border": g("border"), "editorWidget.resizeBorder": g("amber-soft"),
        "editorSuggestWidget.background": g("bg-raised"),
        "editorSuggestWidget.border": g("border"),
        "editorSuggestWidget.foreground": g("fg"),
        "editorSuggestWidget.selectedBackground": g("region"),
        "editorSuggestWidget.selectedForeground": g("fg-bright"),
        "editorSuggestWidget.highlightForeground": g("clay"),
        "editorSuggestWidget.focusHighlightForeground": g("amber"),
        "editorHoverWidget.background": g("bg-raised"),
        "editorHoverWidget.border": g("border"),
        "editorHoverWidget.statusBarBackground": g("bg-hl"),
        "editorGroup.border": g("border"),
        "editorGroupHeader.tabsBackground": g("bg-deep"),
        "editorGroupHeader.tabsBorder": g("bg-hl"),
        "editorGroupHeader.noTabsBackground": g("bg-deep"),
        "editorGroup.dropBackground": alpha("amber", "22"),
        "editorStickyScroll.background": g("bg-hl"),
        "editorStickyScroll.shadow": "#00000066",
        "editorStickyScrollHover.background": g("bg-raised"),
        "minimap.background": g("bg"),
        "minimap.selectionHighlight": g("region"),
        "minimap.findMatchHighlight": g("amber-soft"),
        "minimap.errorHighlight": g("rose-soft"),
        "minimap.warningHighlight": g("amber-soft"),
        "minimapGutter.addedBackground": g("sage-soft"),
        "minimapGutter.modifiedBackground": g("slate-soft"),
        "minimapGutter.deletedBackground": g("rose-soft"),
        "peekView.border": g("amber-soft"),
        "peekViewEditor.background": g("bg-deep"),
        "peekViewEditor.matchHighlightBackground": g("amber-muted"),
        "peekViewResult.background": g("bg-hl"),
        "peekViewResult.selectionBackground": g("region"),
        "peekViewResult.matchHighlightBackground": g("amber-muted"),
        "peekViewResult.fileForeground": g("fg"),
        "peekViewResult.lineForeground": g("fg-dim"),
        "peekViewTitle.background": g("bg-raised"),
        "peekViewTitleLabel.foreground": g("fg"),
        "peekViewTitleDescription.foreground": g("fg-dim"),

        # Diff and merge: tint for lines, muted for changed text.
        "diffEditor.insertedLineBackground": g("sage-tint"),
        "diffEditor.removedLineBackground": g("rose-tint"),
        "diffEditor.insertedTextBackground": alpha("sage-muted", "CC"),
        "diffEditor.removedTextBackground": alpha("rose-muted", "CC"),
        "diffEditor.diagonalFill": g("bg-raised"),
        "diffEditorGutter.insertedLineBackground": g("sage-tint"),
        "diffEditorGutter.removedLineBackground": g("rose-tint"),
        "merge.currentHeaderBackground": g("sage-muted"),
        "merge.currentContentBackground": g("sage-tint"),
        "merge.incomingHeaderBackground": g("slate-muted"),
        "merge.incomingContentBackground": g("slate-tint"),
        "merge.commonHeaderBackground": g("bg-raised"),
        "merge.commonContentBackground": g("bg-hl"),

        # Window chrome: deep surfaces around the editor.
        "titleBar.activeBackground": g("bg-deep"), "titleBar.activeForeground": g("fg-dim"),
        "titleBar.inactiveBackground": g("bg-deep"), "titleBar.inactiveForeground": g("comment"),
        "titleBar.border": g("bg-hl"),
        "commandCenter.background": g("bg-hl"), "commandCenter.foreground": g("fg-dim"),
        "commandCenter.border": g("border"),
        "commandCenter.activeBackground": g("bg-raised"),
        "activityBar.background": g("bg-deep"), "activityBar.foreground": g("fg"),
        "activityBar.inactiveForeground": g("faint"), "activityBar.border": g("bg-hl"),
        "activityBar.activeBorder": g("amber"),
        "activityBar.activeBackground": g("bg-hl"),
        "activityBarBadge.background": g("amber"), "activityBarBadge.foreground": g("bg-deep"),
        "sideBar.background": g("bg-deep"), "sideBar.foreground": g("fg-dim"),
        "sideBar.border": g("bg-hl"), "sideBarTitle.foreground": g("fg"),
        "sideBarSectionHeader.background": g("bg-deep"),
        "sideBarSectionHeader.foreground": g("fg"),
        "sideBarSectionHeader.border": g("bg-hl"),
        "list.activeSelectionBackground": g("region"),
        "list.activeSelectionForeground": g("fg-bright"),
        "list.activeSelectionIconForeground": g("fg-bright"),
        "list.inactiveSelectionBackground": g("bg-raised"),
        "list.inactiveSelectionForeground": g("fg"),
        "list.hoverBackground": g("bg-hl"), "list.hoverForeground": g("fg"),
        "list.focusOutline": g("amber-soft"), "list.focusBackground": g("bg-raised"),
        "list.highlightForeground": g("amber"),
        "list.focusHighlightForeground": g("amber-strong"),
        "list.errorForeground": g("rose"), "list.warningForeground": g("amber"),
        "list.invalidItemForeground": g("rose-soft"),
        "list.deemphasizedForeground": g("faint"),
        "list.dropBackground": alpha("amber", "22"),
        "listFilterWidget.background": g("bg-raised"),
        "listFilterWidget.outline": g("amber-soft"),
        "listFilterWidget.noMatchesOutline": g("rose"),
        "tree.indentGuidesStroke": g("border"),
        "tree.inactiveIndentGuidesStroke": g("bg-raised"),
        "tab.activeBackground": g("bg"), "tab.activeForeground": g("fg-bright"),
        "tab.activeBorderTop": g("amber"), "tab.activeBorder": g("bg"),
        "tab.inactiveBackground": g("bg-deep"), "tab.inactiveForeground": g("comment"),
        "tab.border": g("bg-deep"), "tab.hoverBackground": g("bg-hl"),
        "tab.hoverForeground": g("fg"),
        "tab.unfocusedActiveForeground": g("fg-dim"),
        "tab.unfocusedActiveBorderTop": g("border"),
        "tab.unfocusedInactiveForeground": g("faint"),
        "tab.modifiedBorder": g("slate-soft"),
        "editorGroupHeader.border": g("bg-hl"),
        "breadcrumb.foreground": g("comment"), "breadcrumb.focusForeground": g("fg"),
        "breadcrumb.activeSelectionForeground": g("amber"),
        "breadcrumb.background": g("bg"),
        "breadcrumbPicker.background": g("bg-raised"),
        "statusBar.background": g("bg-deep"), "statusBar.foreground": g("fg-dim"),
        "statusBar.border": g("bg-hl"),
        "statusBar.debuggingBackground": g("copper"),
        "statusBar.debuggingForeground": g("bg-deep"),
        "statusBar.noFolderBackground": g("bg-deep"),
        "statusBarItem.hoverBackground": g("bg-raised"),
        "statusBarItem.activeBackground": g("region"),
        "statusBarItem.prominentBackground": g("bg-raised"),
        "statusBarItem.remoteBackground": g("amber-muted"),
        "statusBarItem.remoteForeground": g("amber-strong"),
        "statusBarItem.errorBackground": g("rose"),
        "statusBarItem.errorForeground": g("bg-deep"),
        "statusBarItem.warningBackground": g("amber-muted"),
        "statusBarItem.warningForeground": g("amber-strong"),
        "panel.background": g("bg-deep"), "panel.border": g("border"),
        "panelTitle.activeForeground": g("fg"), "panelTitle.activeBorder": g("amber"),
        "panelTitle.inactiveForeground": g("comment"),
        "panelInput.border": g("border"),
        "panelSectionHeader.background": g("bg-hl"),
        "outputView.background": g("bg-deep"),

        # Terminal
        "terminal.background": g("bg-deep"), "terminal.foreground": g("fg"),
        "terminal.border": g("border"),
        "terminalCursor.foreground": g("amber"),
        "terminal.selectionBackground": g("region"),
        "terminal.findMatchBackground": g("amber-muted"),
        "terminal.findMatchHighlightBackground": alpha("amber", "2E"),
        "terminalCommandDecoration.defaultBackground": g("guide"),
        "terminalCommandDecoration.successBackground": g("sage-soft"),
        "terminalCommandDecoration.errorBackground": g("rose-soft"),

        # Controls
        "input.background": g("bg-hl"), "input.foreground": g("fg"),
        "input.border": g("border"), "input.placeholderForeground": g("faint"),
        "inputOption.activeBorder": g("amber-soft"),
        "inputOption.activeBackground": g("amber-muted"),
        "inputOption.activeForeground": g("amber-strong"),
        "inputOption.hoverBackground": g("bg-raised"),
        "inputValidation.errorBackground": g("rose-tint"),
        "inputValidation.errorBorder": g("rose-soft"),
        "inputValidation.warningBackground": g("amber-tint"),
        "inputValidation.warningBorder": g("amber-soft"),
        "inputValidation.infoBackground": g("slate-tint"),
        "inputValidation.infoBorder": g("slate-soft"),
        "dropdown.background": g("bg-hl"), "dropdown.border": g("border"),
        "dropdown.foreground": g("fg"), "dropdown.listBackground": g("bg-raised"),
        "button.background": g("amber"), "button.foreground": g("bg-deep"),
        "button.hoverBackground": g("amber-strong"),
        "button.border": "#00000000", "button.separator": alpha("bg-deep", "66"),
        "button.secondaryBackground": g("bg-raised"),
        "button.secondaryForeground": g("fg"),
        "button.secondaryHoverBackground": g("region"),
        "badge.background": g("amber-muted"), "badge.foreground": g("amber-strong"),
        "checkbox.background": g("bg-hl"), "checkbox.border": g("border"),
        "checkbox.foreground": g("fg"),
        "toolbar.hoverBackground": g("bg-raised"),
        "toolbar.activeBackground": g("region"),
        "quickInput.background": g("bg-raised"), "quickInput.foreground": g("fg"),
        "quickInputList.focusBackground": g("region"),
        "quickInputList.focusForeground": g("fg-bright"),
        "quickInputTitle.background": g("bg-hl"),
        "pickerGroup.foreground": g("clay"), "pickerGroup.border": g("border"),
        "keybindingLabel.background": g("bg-hl"), "keybindingLabel.foreground": g("fg"),
        "keybindingLabel.border": g("border"), "keybindingLabel.bottomBorder": g("guide"),
        "menu.background": g("bg-raised"), "menu.foreground": g("fg"),
        "menu.selectionBackground": g("region"), "menu.selectionForeground": g("fg-bright"),
        "menu.separatorBackground": g("border"), "menu.border": g("border"),
        "menubar.selectionBackground": g("bg-raised"),
        "notifications.background": g("bg-raised"), "notifications.foreground": g("fg"),
        "notifications.border": g("border"),
        "notificationCenterHeader.background": g("bg-hl"),
        "notificationLink.foreground": g("slate"),
        "notificationsErrorIcon.foreground": g("rose"),
        "notificationsWarningIcon.foreground": g("amber"),
        "notificationsInfoIcon.foreground": g("slate"),
        "banner.background": g("amber-muted"), "banner.foreground": g("amber-strong"),

        # Source control and debugging
        "gitDecoration.addedResourceForeground": g("sage"),
        "gitDecoration.untrackedResourceForeground": g("sage-soft"),
        "gitDecoration.modifiedResourceForeground": g("slate"),
        "gitDecoration.stageModifiedResourceForeground": g("slate-soft"),
        "gitDecoration.deletedResourceForeground": g("rose"),
        "gitDecoration.renamedResourceForeground": g("slate"),
        "gitDecoration.conflictingResourceForeground": g("amber"),
        "gitDecoration.ignoredResourceForeground": g("faint"),
        "gitDecoration.submoduleResourceForeground": g("copper-soft"),
        "scmGraph.foreground1": g("clay"), "scmGraph.foreground2": g("slate"),
        "scmGraph.foreground3": g("amber"), "scmGraph.foreground4": g("sage"),
        "scmGraph.foreground5": g("moss"),
        "debugToolBar.background": g("bg-raised"),
        "debugIcon.breakpointForeground": g("rose"),
        "debugIcon.startForeground": g("sage"),
        "debugConsole.infoForeground": g("slate"),
        "debugConsole.warningForeground": g("amber"),
        "debugConsole.errorForeground": g("rose"),
        "debugTokenExpression.name": g("slate"), "debugTokenExpression.value": g("fg"),
        "debugTokenExpression.string": g("sage"),
        "debugTokenExpression.number": g("plum"),
        "debugTokenExpression.boolean": g("plum"),
        "debugTokenExpression.error": g("rose"),
        "editor.stackFrameHighlightBackground": g("amber-tint"),
        "editor.focusedStackFrameHighlightBackground": g("sage-tint"),
        "testing.iconPassed": g("sage"), "testing.iconFailed": g("rose"),
        "testing.iconQueued": g("amber"), "testing.iconSkipped": g("faint"),

        # Misc
        "welcomePage.tileBackground": g("bg-hl"),
        "welcomePage.tileHoverBackground": g("bg-raised"),
        "walkThrough.embeddedEditorBackground": g("bg-deep"),
        "settings.headerForeground": g("fg-bright"),
        "settings.modifiedItemIndicator": g("slate-soft"),
        "settings.focusedRowBackground": g("bg-hl"),
        "charts.foreground": g("fg"), "charts.lines": g("guide"),
        "charts.red": g("rose"), "charts.orange": g("copper"), "charts.yellow": g("amber"),
        "charts.green": g("sage"), "charts.blue": g("slate"), "charts.purple": g("plum"),
    }
    # Terminal ANSI colors come from the shared term-* roles.
    for name, *_ in TERMINAL:
        cap = name.capitalize()
        c[f"terminal.ansi{cap}"] = g(f"term-{name}")
        c[f"terminal.ansiBright{cap}"] = g(f"term-bright-{name}")
    return c


# --- VS Code: syntax ---------------------------------------------------------

def rule(p, name, scope, color=None, style=None):
    s = {}
    if color:
        s["foreground"] = p[color]
    if style is not None:
        s["fontStyle"] = style
    # Scopes are space separated; ">" joins a descendant selector,
    # e.g. "string.regexp>keyword.other" means "string.regexp keyword.other".
    return {"name": name, "scope": [x.replace(">", " ") for x in scope.split()],
            "settings": s}


def token_rules(p):
    def r(*args):
        return rule(p, *args)
    general = [
        # Roles shared by every language.  Order matters only for equal
        # specificity; per-language fixes below use longer scopes and win.
        r("Comments", "comment punctuation.definition.comment", "comment-text", "italic"),
        r("Doc comments", "comment.block.documentation string.quoted.docstring "
          "comment.line.documentation comment.line.triple-slash", "doc-text", "italic"),
        r("Doc tags", "storage.type.class.jsdoc keyword.other.documentation "
          "comment.block.documentation>storage.type.class", "copper-soft", "italic"),
        r("Doc parameters", "variable.other.jsdoc "
          "comment.block.documentation>variable.parameter", "slate-soft", "italic"),
        r("Doc types", "comment.block.documentation>entity.name.type", "amber-soft", "italic"),

        r("Keywords", "keyword keyword.control storage storage.type storage.modifier "
          "keyword.other.using keyword.other.import variable.language.super", "clay"),
        r("Operators and punctuation", "keyword.operator punctuation meta.brace "
          "punctuation.separator punctuation.terminator punctuation.accessor", "fg-dim"),
        r("Word operators", "keyword.operator.new keyword.operator.expression "
          "keyword.operator.logical.python keyword.operator.wordlike "
          "keyword.operator.sizeof keyword.operator.typeof keyword.operator.instanceof "
          "keyword.operator.alignof keyword.operator.delete keyword.operator.cast", "clay"),

        r("Strings", "string string.quoted string.template "
          "punctuation.definition.string", "sage"),
        r("String interpolation", "punctuation.definition.template-expression "
          "punctuation.section.embedded punctuation.definition.interpolation "
          "punctuation.section.interpolation", "copper"),
        r("Embedded code", "meta.embedded meta.template.expression "
          "meta.interpolation source.groovy.embedded", "fg"),
        r("Regex", "string.regexp", "copper"),
        r("Regex operators", "keyword.operator.quantifier.regexp "
          "keyword.operator.or.regexp keyword.control.anchor.regexp "
          "keyword.operator.negation.regexp constant.other.character-class.regexp "
          "punctuation.definition.group.regexp punctuation.definition.character-class.regexp "
          "constant.character.character-class.regexp", "plum"),
        r("Regex groups and classes", "string.regexp>constant.character.character-class "
          "string.regexp>keyword.operator string.regexp>punctuation.definition.group "
          "support.other.escape.special.regexp", "plum"),
        r("Escapes and placeholders", "constant.character.escape constant.other.placeholder "
          "constant.character.format.placeholder constant.character.string.escape", "copper"),

        r("Numbers", "constant.numeric", "plum"),
        r("Language constants", "constant.language support.constant "
          "constant.character constant.other", "plum"),
        r("Named constants", "variable.other.constant.property variable.other.enummember "
          "entity.name.constant constant.other.caps", "plum"),

        r("Functions", "entity.name.function meta.function-call.generic variable.function "
          "support.function.any-method entity.name.method meta.method-call entity.name.command", "moss"),
        r("Builtins", "support.function support.function.builtin support.variable "
          "support.other keyword.other.special-method", "copper"),
        r("Macros", "entity.name.function.macro entity.name.function.preprocessor "
          "support.function.macro", "copper"),
        r("Self and this", "variable.language.this variable.language.self "
          "variable.language.special.self variable.parameter.function.language.special.self "
          "variable.language.special.cls variable.parameter.function.language.special.cls",
          "copper", "italic"),
        r("Other language variables", "variable.language", "copper"),

        r("Types", "entity.name.type entity.name.class entity.name.struct entity.name.enum "
          "entity.name.interface entity.name.trait entity.name.union entity.name.namespace "
          "entity.name.module entity.name.scope-resolution entity.name.package support.type "
          "support.class entity.other.inherited-class entity.name.type.parameter "
          "storage.type.primitive storage.type.built-in storage.type.numeric "
          "storage.type.generic", "amber"),

        r("Variables", "variable variable.other meta.definition.variable entity.name.variable "
          "variable.other.readwrite", "fg"),
        r("Declared constants", "variable.other.constant", "slate"),
        r("Parameters", "variable.parameter meta.parameter entity.name.variable.parameter",
          "slate"),
        r("Properties and fields", "variable.other.property variable.other.object.property "
          "variable.object.property meta.object-literal.key support.type.property-name "
          "variable.other.member entity.name.variable.field entity.name.variable.property "
          "meta.field.declaration entity.name.tag.yaml", "slate"),
        r("Sigil variables", "variable.other.normal.shell variable.other.assignment.shell "
          "variable.other.bracket.shell variable.other.special.shell "
          "variable.other.positional.shell variable.parameter.positional "
          "variable.other.readwrite.instance variable.other.readwrite.class "
          "variable.other.readwrite.global variable.other.php variable.other.makefile "
          "variable.other.perl variable.other.readwrite.perl variable.css "
          "variable.argument.css variable.scss variable.less", "slate"),
        r("Sigil punctuation", "punctuation.definition.variable", "slate-soft"),

        r("Preprocessor and directives", "meta.preprocessor keyword.control.directive "
          "punctuation.definition.directive keyword.preprocessor", "copper"),
        r("Decorators, annotations, attributes", "meta.decorator entity.name.function.decorator "
          "punctuation.decorator meta.attribute storage.type.annotation "
          "punctuation.definition.annotation storage.modifier.attribute "
          "entity.name.function.attribute meta.annotation", "copper"),
        r("Labels and lifetimes", "entity.name.label storage.modifier.lifetime "
          "entity.name.type.lifetime punctuation.definition.lifetime", "plum", "italic"),

        # Markup
        r("Tags", "entity.name.tag meta.tag.sgml", "moss"),
        r("Tag punctuation", "punctuation.definition.tag", "fg-dim"),
        r("Components", "support.class.component entity.name.tag.custom", "amber"),
        r("Attributes", "entity.other.attribute-name", "slate"),
        r("Entities", "constant.character.entity", "copper"),
        r("Headings", "markup.heading entity.name.section "
          "punctuation.definition.heading", "amber", "bold"),
        r("Bold", "markup.bold", "fg-bright", "bold"),
        r("Italic", "markup.italic", "fg", "italic"),
        r("Strikethrough", "markup.strikethrough", "comment", "strikethrough"),
        r("Inline code", "markup.inline.raw markup.raw", "plum"),
        r("Code fences", "markup.fenced_code punctuation.definition.markdown "
          "fenced_code.block.language", "comment"),
        r("Links", "markup.underline.link string.other.link meta.link "
          "meta.image.inline", "slate"),
        r("Quotes", "markup.quote", "fg-dim", "italic"),
        r("Lists", "punctuation.definition.list markup.list "
          "punctuation.definition.list.begin", "clay"),
        r("Separators", "meta.separator.markdown", "guide"),

        # Diff
        r("Inserted", "markup.inserted meta.diff.header.to-file "
          "punctuation.definition.inserted", "sage"),
        r("Deleted", "markup.deleted meta.diff.header.from-file "
          "punctuation.definition.deleted", "rose"),
        r("Changed", "markup.changed punctuation.definition.changed", "amber"),
        r("Diff range", "meta.diff.range meta.diff.header meta.diff.index", "clay"),

        r("Invalid", "invalid invalid.illegal", "rose"),
        r("Deprecated", "invalid.deprecated", "amber", "strikethrough"),
    ]

    # Per-language fixes.  Grammars disagree on scope names, so these map
    # each language's own scopes back onto the shared roles above.
    langs = [
        # Python
        r("Python: number prefixes", "storage.type.number.python "
          "storage.type.imaginary.number.python", "plum"),
        r("Python: string prefixes", "storage.type.string.python", "copper"),
        r("Python: magic methods", "support.function.magic.python", "copper"),
        r("Python: exceptions", "support.type.exception.python", "amber"),
        r("Python: f-string fields", "meta.fstring.python>constant.character.format.placeholder",
          "copper"),
        r("Python: keyword arguments", "variable.parameter.function-call.python", "slate"),

        # JavaScript / TypeScript
        r("JS/TS: regex flags", "string.regexp>keyword.other", "copper"),
        r("JS/TS: module names", "variable.other.readwrite.alias "
          "entity.name.type.module", "amber"),
        r("JS/TS: object types", "support.type.object support.class.builtin "
          "support.class.promise", "amber"),
        r("JS/TS: globals", "support.variable.dom support.variable.object "
          "support.class.console support.variable.property", "copper"),
        r("JS/TS: type keywords", "keyword.operator.type.annotation "
          "keyword.operator.optional", "fg-dim"),
        r("JSX: components", "support.class.component.js support.class.component.ts "
          "support.class.component.tsx support.class.component.jsx", "amber"),

        # Go
        r("Go: built-in types", "storage.type.numeric.go storage.type.string.go "
          "storage.type.boolean.go storage.type.error.go storage.type.byte.go "
          "storage.type.rune.go storage.type.uintptr.go storage.type.any.go "
          "storage.type.comparable.go", "amber"),
        r("Go: packages", "entity.name.package.go entity.name.import.go", "amber"),
        r("Go: constants", "variable.other.constant.go", "plum"),
        r("Go: builtins", "entity.name.function.support.builtin.go", "copper"),

        # Rust
        r("Rust: let", "storage.type.rust", "clay"),
        r("Rust: built-in types", "storage.type.numeric.rust storage.type.primitive.rust "
          "entity.name.type.primitive.rust entity.name.type.numeric.rust "
          "storage.type.core.rust", "amber"),
        r("Rust: macros", "entity.name.function.macro.rust support.macro.rust", "copper"),
        r("Rust: attributes", "meta.attribute.rust", "copper"),
        r("Rust: constants", "constant.other.caps.rust", "plum"),
        r("Rust: modifiers", "storage.modifier.mut.rust storage.modifier.visibility.rust "
          "keyword.other.unsafe.rust", "clay"),

        # C / C++
        r("C/C++: scope resolution", "entity.name.scope-resolution "
          "entity.name.scope-resolution.template", "amber"),
        r("C/C++: pointers and references", "storage.modifier.pointer "
          "storage.modifier.reference", "fg-dim"),
        r("C/C++: macros", "entity.name.function.preprocessor entity.name.function.macro",
          "copper"),
        r("C/C++: include paths", "meta.preprocessor.include>string "
          "string.quoted.other.lt-gt.include", "sage"),
        r("C/C++: typedefs", "support.type.posix-reserved support.type.built-in", "amber"),

        # Java / Kotlin / Scala
        r("Java: package paths", "storage.modifier.package.java storage.modifier.import.java "
          "entity.name.package.kotlin entity.name.package.scala", "amber"),
        r("Java: generics", "storage.type.generic.java", "amber"),
        r("Java: object types", "storage.type.java storage.type.object.array.java", "amber"),

        # C#
        r("C#: built-in types", "keyword.type.cs keyword.type.int.cs keyword.type.bool.cs "
          "keyword.type.string.cs keyword.type.void.cs keyword.type.object.cs "
          "keyword.type.double.cs keyword.type.float.cs keyword.type.long.cs "
          "keyword.type.char.cs keyword.type.byte.cs keyword.type.decimal.cs", "amber"),
        r("C#: var", "storage.type.var.cs keyword.type.var.cs", "clay"),
        r("C#: locals", "entity.name.variable.local.cs", "fg"),

        # PHP
        r("PHP: built-in types", "keyword.other.type.php", "amber"),
        r("PHP: self/static/parent", "storage.type.php variable.language.self.php "
          "variable.language.static.php variable.language.parent.php", "copper"),
        r("PHP: open/close tags", "punctuation.section.embedded.begin.php "
          "punctuation.section.embedded.end.php", "copper"),

        # Ruby
        r("Ruby: symbols", "constant.other.symbol.ruby constant.language.symbol.ruby "
          "constant.other.symbol.hashkey.ruby", "plum"),
        r("Ruby: block params", "variable.other.block.ruby", "slate"),
        r("Ruby: constants", "variable.other.constant.ruby", "plum"),

        # Swift / Objective-C / Dart / Kotlin
        r("Swift: attributes", "storage.modifier.attribute.swift "
          "punctuation.definition.attribute.swift", "copper"),
        r("Swift: types", "support.type.swift meta.type-name.swift", "amber"),

        # Shell / Make / Docker / PowerShell
        r("Shell: commands", "entity.name.command.shell", "moss"),
        r("Shell: options", "constant.other.option", "fg-dim"),
        r("Shell: here-doc delimiters", "keyword.control.heredoc-token.shell", "copper"),
        r("Make: targets", "entity.name.function.target.makefile", "moss"),
        r("Make: automatic variables", "variable.language.makefile", "copper"),
        r("Dockerfile: instructions", "keyword.other.special-method.dockerfile "
          "keyword.control.dockerfile", "clay"),
        r("PowerShell: variables", "variable.other.readwrite.powershell "
          "punctuation.definition.variable.powershell", "slate"),

        # SQL
        r("SQL: tables and columns", "constant.other.table-name.sql "
          "constant.other.database-name.sql", "slate"),
        r("SQL: types", "storage.type.sql", "amber"),

        # Lua
        r("Lua: tables", "variable.other.table.lua", "fg"),
        r("Lua: library", "support.function.library.lua", "copper"),

        # Emacs Lisp (monadica.elisp-vscode-grammar, scope source.elisp) and
        # other Lisps.  Follows Emacs's own font-lock: special forms are
        # keywords, :keywords use the builtin color, quoted symbols are
        # constants, &optional/&rest are types, defvar names are variables.
        r("Lisp: definitions and special forms", "keyword.control.definition.elisp "
          "keyword.control.declaration.elisp keyword.control.struct.elisp "
          "storage.type.function-type.lisp storage.type.function.lisp "
          "storage.control.clojure", "clay"),
        r("Lisp: keyword symbols", "constant.other.keyword.elisp "
          "constant.keyword.clojure constant.other.keyword.lisp", "copper"),
        r("Lisp: quote and backquote", "punctuation.definition.quote.elisp "
          "punctuation.definition.quoted "
          "keyword.operator.macro.clojure keyword.operator.quote.lisp", "copper"),
        r("Lisp: quoted symbols", "constant.other.symbol.elisp "
          "constant.other.symbol.lisp meta.quoted.expression.clojure", "plum"),
        r("Lisp: nil and t", "constant.language.boolean.elisp "
          "constant.language.nil.clojure constant.language.boolean.clojure", "plum"),
        r("Lisp: argument markers", "entity.name.type.elisp "
          "keyword.other.lambda-list.lisp", "amber"),
        r("Lisp: defined variables", "variable.other.elisp variable.other.global.elisp "
          "variable.other.global.earmuffs.lisp", "slate"),
        r("Lisp: builtins", "support.function.builtin.elisp "
          "support.variable.builtin.elisp", "copper"),
        # The elisp grammar tags the first symbol in every list as
        # support.function, including let bindings and parameters.  Emacs
        # leaves calls uncolored, so do the same and avoid false amber.
        r("Lisp: calls", "support.function.elisp", "fg"),
        r("Lisp: metadata", "meta.metadata.simple.clojure "
          "meta.metadata.map.clojure", "copper"),
        r("Lisp: definition names", "entity.name.function.elisp "
          "entity.global.clojure entity.name.function.lisp", "moss"),
        r("Lisp: characters", "constant.character.elisp", "copper"),

        # CSS / SCSS / Less
        r("CSS: selectors", "entity.other.attribute-name.class.css "
          "entity.other.attribute-name.id.css entity.other.attribute-name.class.scss "
          "entity.other.attribute-name.id.scss", "moss"),
        r("CSS: tag selectors", "entity.name.tag.css entity.name.tag.scss "
          "entity.name.tag.less", "moss"),
        r("CSS: pseudo selectors", "entity.other.attribute-name.pseudo-class "
          "entity.other.attribute-name.pseudo-element", "copper"),
        r("CSS: properties", "support.type.property-name.css meta.property-name.css "
          "support.type.vendored.property-name", "slate"),
        r("CSS: values", "support.constant.property-value.css meta.property-value.css "
          "support.constant.font-name support.constant.color", "plum"),
        r("CSS: units", "keyword.other.unit", "plum-soft"),
        r("CSS: colors", "constant.other.color", "plum"),
        r("CSS: at-rules", "keyword.control.at-rule", "clay"),
        r("CSS: !important", "keyword.other.important", "rose"),

        # Data formats
        r("JSON: keys", "support.type.property-name.json "
          "string.json>support.type.property-name", "slate"),
        r("YAML: keys", "entity.name.tag.yaml", "slate"),
        r("YAML: anchors and aliases", "variable.other.anchor.yaml variable.other.alias.yaml "
          "punctuation.definition.anchor.yaml punctuation.definition.alias.yaml", "copper"),
        r("YAML: block scalars", "keyword.control.flow.block-scalar", "fg-dim"),
        r("TOML: tables", "support.type.property-name.table.toml "
          "entity.other.attribute-name.table.toml", "amber", "bold"),
        r("TOML: keys", "support.type.property-name.toml keyword.key.toml", "slate"),
        r("INI: sections", "entity.name.section.group-title.ini", "amber", "bold"),
        r("INI: keys", "keyword.other.definition.ini", "slate"),
        r("dotenv: values", "property.value.dotenv", "fg"),
        r("dotenv: keys", "variable.key.dotenv", "slate"),
        r("dotenv: export", "keyword.key.export.dotenv", "clay"),
        r("dotenv: interpolation", "variable.interpolation.dotenv "
          "keyword.interpolation.begin.dotenv keyword.interpolation.end.dotenv", "copper"),
        r("Git commit: subject", "meta.scope.subject.git-commit", "amber"),
        r("Git commit: overlong subject", "invalid.deprecated.line-too-long.git-commit "
          "invalid.illegal.line-too-long.git-commit", "rose"),
        r("Git commit: file names", "string.unquoted.filename.git-commit", "fg-dim"),
        r("Git rebase: actions", "support.function.git-rebase", "clay"),
        r("Git rebase: hashes", "constant.sha.git-rebase", "comment"),
        r("XML: namespaces", "entity.name.tag.namespace entity.other.attribute-name.namespace",
          "amber"),
    ]
    return general + langs


def semantic_rules(p):
    g = p.get
    return {
        "namespace": g("amber"), "type": g("amber"), "class": g("amber"),
        "interface": g("amber"), "enum": g("amber"), "struct": g("amber"),
        "typeParameter": g("amber"), "builtinType": g("amber"),
        "function": g("moss"), "method": g("moss"),
        "function.defaultLibrary": g("copper"), "method.defaultLibrary": g("copper"),
        "class.defaultLibrary": g("amber"),
        "macro": g("copper"), "decorator": g("copper"), "attribute": g("copper"),
        "variable": g("fg"),
        "variable.constant": g("plum"), "variable.defaultLibrary": g("copper"),
        "variable.readonly.defaultLibrary": g("copper"),
        "parameter": g("slate"), "property": g("slate"),
        "enumMember": g("plum"), "event": g("slate"), "label": g("plum"),
        "selfKeyword": {"foreground": g("copper"), "fontStyle": "italic"},
        "selfParameter": {"foreground": g("copper"), "fontStyle": "italic"},
        "lifetime": {"foreground": g("plum"), "fontStyle": "italic"},
        "comment": {"foreground": g("comment-text"), "fontStyle": "italic"},
        "*.deprecated": {"fontStyle": "strikethrough"},
    }


def theme(variant, p):
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": variant["label"],
        "type": variant["kind"],
        "semanticHighlighting": True,
        "colors": workbench(p),
        "tokenColors": token_rules(p),
        "semanticTokenColors": semantic_rules(p),
    }


def from_template(variant, p, template):
    """Fill a template (tools/sources/*.json) with a variant's colors.

    Colors in a template are palette roles, optionally with a hex alpha:
    "moss" or "moss/88".  An unknown role raises KeyError.
    """
    def color(spec):
        role, _, alpha = spec.partition("/")
        return p[role] + alpha

    def settings(s):
        return dict(s, foreground=color(s["foreground"])) if "foreground" in s else s

    colors = {k: color(v) for k, v in template["colors"].items()}
    for name, *_ in TERMINAL:
        colors[f"terminal.ansi{name.capitalize()}"] = p[f"term-{name}"]
        colors[f"terminal.ansiBright{name.capitalize()}"] = p[f"term-bright-{name}"]
    return {
        "$schema": template["$schema"],
        "name": variant["label"],
        "type": variant["kind"],
        "semanticHighlighting": template["semanticHighlighting"],
        "colors": colors,
        "semanticTokenColors": {k: settings(v) if isinstance(v, dict) else color(v)
                                for k, v in template["semanticTokenColors"].items()},
        "tokenColors": [dict(r, settings=settings(r["settings"]))
                        for r in template["tokenColors"]],
    }


def file_name(variant):
    return f"{variant['theme']}-color-theme.json"
