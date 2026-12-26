// Tokenize a file with VS Code's bundled grammars and a color theme, and
// print lines of [text, foreground, fontStyle] runs as JSON.
//
//   node vscode-tokens.mjs THEME.json LANGUAGE-ID FILE
//
// Uses vscode-textmate, the engine VS Code itself uses, so colors match the
// editor exactly (semantic highlighting from language servers aside).

import fs from "fs";
import path from "path";
import vsctm from "vscode-textmate";
import oniguruma from "vscode-oniguruma";

const EXT = process.env.VSCODE_EXTENSIONS ||
  "/Applications/Visual Studio Code.app/Contents/Resources/app/extensions";
const [themePath, language, file] = process.argv.slice(2);
const theme = JSON.parse(fs.readFileSync(themePath, "utf8"));

const byScope = {}, byLang = {}, injections = {};
for (const ext of fs.readdirSync(EXT)) {
  const pj = path.join(EXT, ext, "package.json");
  if (!fs.existsSync(pj)) continue;
  for (const g of JSON.parse(fs.readFileSync(pj, "utf8")).contributes?.grammars || []) {
    const p = path.join(EXT, ext, g.path);
    if (g.scopeName) byScope[g.scopeName] = p;
    if (g.language && g.scopeName) byLang[g.language] = g.scopeName;
    for (const t of g.injectTo || []) (injections[t] ||= []).push(g.scopeName);
  }
}

const here = path.dirname(new URL(import.meta.url).pathname);
const wasm = fs.readFileSync(path.join(here, "node_modules/vscode-oniguruma/release/onig.wasm")).buffer;
await oniguruma.loadWASM(wasm);
const registry = new vsctm.Registry({
  onigLib: Promise.resolve({
    createOnigScanner: (s) => new oniguruma.OnigScanner(s),
    createOnigString: (s) => new oniguruma.OnigString(s),
  }),
  loadGrammar: async (scope) => byScope[scope] &&
    vsctm.parseRawGrammar(fs.readFileSync(byScope[scope], "utf8"), byScope[scope]),
  getInjections: (scope) => injections[scope],
  theme: {
    name: "t",
    settings: [{ settings: { foreground: theme.colors["editor.foreground"],
                             background: theme.colors["editor.background"] } },
               ...theme.tokenColors],
  },
});
const colorMap = registry.getColorMap();
const grammar = await registry.loadGrammar(byLang[language]);
if (!grammar) throw new Error(`no grammar for ${language}`);

// Font style bits in token metadata (vscode-textmate 9).
const ITALIC = 1, BOLD = 2, UNDERLINE = 4, STRIKE = 8;
let rule = vsctm.INITIAL;
const lines = [];
for (const line of fs.readFileSync(file, "utf8").replace(/\n$/, "").split("\n")) {
  const r = grammar.tokenizeLine2(line, rule);
  const runs = [];
  for (let i = 0; i < r.tokens.length; i += 2) {
    const start = r.tokens[i];
    const end = i + 2 < r.tokens.length ? r.tokens[i + 2] : line.length;
    const meta = r.tokens[i + 1];
    const style = (meta >>> 11) & 0xf;
    runs.push([line.slice(start, end), colorMap[(meta >>> 15) & 0x1ff],
               { italic: !!(style & ITALIC), bold: !!(style & BOLD),
                 underline: !!(style & UNDERLINE), strike: !!(style & STRIKE) }]);
  }
  lines.push(runs);
  rule = r.ruleStack;
}
process.stdout.write(JSON.stringify(lines));
