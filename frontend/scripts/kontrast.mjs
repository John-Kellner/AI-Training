// Liest src/design/tokens.css, berechnet die WCAG-Kontraste aller Farbpaare
// und gibt eine Markdown-Tabelle aus. Exit-Code 1, wenn ein Paar das Ziel verfehlt.
// Aufruf: npm run kontrast
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { bewerte } from "../src/design/kontrast.js";

const pfad = fileURLToPath(new URL("../src/design/tokens.css", import.meta.url));
const css = readFileSync(pfad, "utf8");
const tokens = {};
for (const [, name, wert] of css.matchAll(/(--color-[\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\s*;/g)) {
  tokens[name] = wert.toUpperCase();
}

const ergebnis = bewerte(tokens);
console.log("| Vordergrund | Hintergrund | Verwendung | Kontrast | Ziel | Ergebnis |");
console.log("|---|---|---|---|---|---|");
for (const e of ergebnis) {
  const zahl = e.wert.toFixed(2).replace(".", ",");
  console.log(
    `| \`${e.vg}\` ${e.vgWert} | \`${e.hg}\` ${e.hgWert} | ${e.wofuer} | ${zahl}:1 | ${e.ziel}:1 | ${e.ok ? "erfüllt" : "**verfehlt**"} |`,
  );
}
const fehler = ergebnis.filter((e) => !e.ok);
if (fehler.length) {
  console.error(`\n${fehler.length} Paar(e) unter dem Ziel.`);
  process.exit(1);
}
