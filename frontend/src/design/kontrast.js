// WCAG-2.x-Kontrastberechnung und die Liste aller Farbpaare der Tokens.
// Genutzt von scripts/kontrast.mjs (Bericht) und tests/designsystem.spec.js (Prüfung).

export const ZIEL_TEXT = 7; // WCAG AAA für normalen Text (Vorgabe T-017)
export const ZIEL_UI = 3; // WCAG 1.4.11 für Rahmen, Fokus und Bedienelemente

function kanal(wert) {
  const c = wert / 255;
  return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
}

export function hexZuRgb(hex) {
  const h = hex.trim().replace("#", "");
  const voll = h.length === 3 ? [...h].map((z) => z + z).join("") : h;
  return [0, 2, 4].map((i) => parseInt(voll.slice(i, i + 2), 16));
}

export function luminanz(rgb) {
  const [r, g, b] = rgb.map(kanal);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

export function kontrast(a, b) {
  const la = luminanz(typeof a === "string" ? hexZuRgb(a) : a);
  const lb = luminanz(typeof b === "string" ? hexZuRgb(b) : b);
  return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
}

// [Vordergrund-Token, Hintergrund-Token, Art, Verwendung]
// Art "text": Ziel 7:1. Art "ui": Ziel 3:1 (keine Schrift, nur Formen).
export const PAARE = [
  ["--color-text", "--color-bg", "text", "Fließtext auf Seite"],
  ["--color-text", "--color-surface", "text", "Text in Karte"],
  ["--color-text", "--color-surface-strong", "text", "Text auf Tabellenkopf"],
  ["--color-text-muted", "--color-bg", "text", "Hilfetext auf Seite"],
  ["--color-text-muted", "--color-surface", "text", "Hilfetext in Karte"],
  ["--color-text", "--color-page", "text", "Text direkt auf dem Seitenhintergrund"],
  ["--color-text-muted", "--color-page", "text", "Ortsangabe auf dem Seitenhintergrund"],
  ["--color-text-muted", "--color-surface-strong", "text", "Hilfetext auf Balkenspur"],
  ["--color-on-primary", "--color-primary", "text", "Kopfzeile, Hauptbutton, aktive Navigation"],
  ["--color-on-primary", "--color-primary-pressed", "text", "Hauptbutton gedrückt"],
  ["--color-primary", "--color-bg", "text", "Zweitbutton auf Seite"],
  ["--color-primary", "--color-surface", "text", "Zweitbutton in Karte"],
  ["--color-notice-text", "--color-notice-bg", "text", "Hinweisfläche (Demo-Daten)"],
  ["--color-on-status-ok", "--color-status-ok", "text", "Ampel FLUGBAR"],
  ["--color-on-status-warn", "--color-status-warn", "text", "Ampel EINGESCHRÄNKT"],
  ["--color-on-status-bad", "--color-status-bad", "text", "Ampel NICHT FLUGBAR"],
  ["--color-on-status-unknown", "--color-status-unknown", "text", "Ampel UNBEKANNT"],
  ["--color-status-border", "--color-bg", "text", "Ampel-Symbol im weißen Kreis"],
  ["--color-line", "--color-bg", "ui", "Rahmen von Feldern und Karten"],
  ["--color-line", "--color-surface", "ui", "Feldrahmen in Karte"],
  ["--color-focus", "--color-bg", "ui", "Fokusrahmen auf Seite"],
  ["--color-focus", "--color-surface", "ui", "Fokusrahmen in Karte"],
  ["--color-primary", "--color-bg", "ui", "Fläche Hauptbutton"],
  ["--color-status-border", "--color-surface-strong", "ui", "Rahmen der Balken und Stunden"],
  ["--color-notice-line", "--color-notice-bg", "ui", "Rahmen Hinweisfläche"],
  ["--color-status-border", "--color-status-warn", "ui", "Rahmen Ampel gelb"],
];

export function bewerte(tokens) {
  return PAARE.map(([vg, hg, art, wofuer]) => {
    const wert = kontrast(tokens[vg], tokens[hg]);
    const ziel = art === "text" ? ZIEL_TEXT : ZIEL_UI;
    return { vg, hg, art, wofuer, vgWert: tokens[vg], hgWert: tokens[hg], wert, ziel, ok: wert >= ziel };
  });
}
