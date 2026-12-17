# Designsystem Einsatzplaner (T-017)

Hell, hoher Kontrast, große Bedienelemente für die Nutzung im Freien bei Tageslicht (US-15, E-006, N-003).

## Aufbau
| Datei | Inhalt |
|---|---|
| `src/design/tokens.css` | **Alle** Design-Tokens als CSS-Variablen: Farben, Schrift, Abstände, Radien, Mindestmaße |
| `src/design/components.css` | Grundstil und Komponenten-Styles, nur mit Tokens |
| `src/design/components.jsx` | `AppHeader`, `Button`, `TextField`, `SelectField`, `Card`, `Hinweis`, `StatusAmpel`, `StatusChip`, `BottomNav` |
| `src/design/status.js` | Ampelzustände mit Symbol und Wort (`ok`, `warn`, `bad`, `unknown`) |
| `src/design/kontrast.js` | WCAG-Kontrastberechnung und Liste aller geprüften Farbpaare |
| `scripts/kontrast.mjs` | `npm run kontrast`: Kontrastbericht aus `tokens.css` |
| `src/Startseite.jsx` | Übersicht aller Komponenten mit Demo-Daten |
| `tests/designsystem.spec.js` | Playwright-Tests (Status, Touch-Größe, Kontrast, hell) |

## Regeln
- **Status nie nur über Farbe:** `StatusAmpel` und `StatusChip` zeigen immer Symbol und Wort. Jeder Zustand hat ein eigenes Symbol (✔ ! ✕ ?) und ein eigenes Wort. Das Wort lässt sich nicht weglassen.
- **Touch-Flächen:** mindestens `--touch-min` = 52 px in Höhe und Breite, Hauptaktion 60 px, Navigation 68 px.
- **Navigation unten** (`BottomNav`), fest am unteren Rand in Daumenreichweite, aktiver Eintrag zusätzlich per `aria-current` und Flächenfarbe.
- **Immer hell:** `color-scheme: light`, kein Dunkelmodus, auch wenn das Gerät ihn meldet.
- **Kleinster Text** 0,85 rem (ca. 15 px), Grundschrift 18 px.
- **Keine festen Farbwerte in Komponenten**, nur Tokens.
- Symbole sind einfarbige Textzeichen statt bunter Emojis, damit sie so kräftig wie die Schrift sind.

## Farben tauschen (Corporate Design, F-006)
Die Farben sind Platzhalter aus `prototyp/prototyp-flugbarkeit.html`. Wenn das CD der Behörde vorliegt:
1. Werte im Block „Markenfarben“ (und bei Bedarf Flächen) in `src/design/tokens.css` ändern.
2. `npm run kontrast` ausführen. Ein Paar unter dem Ziel bricht mit Exit-Code 1 ab.
3. `npm run test:e2e`: Der Kontrasttest prüft die tatsächlich geladenen Tokens.
Lesbarkeit und Ampelfarben haben Vorrang vor dem CD (E-006).

## Kontrast (nachgemessen 2026-12-17)
Berechnet nach WCAG 2.x (relative Leuchtdichte). Ziel: **Text mindestens 7:1** (AAA), Formen ohne Schrift (Rahmen, Fokus, Buttonflächen) mindestens 3:1 (WCAG 1.4.11).

| Vordergrund | Hintergrund | Verwendung | Kontrast | Ziel | Ergebnis |
|---|---|---|---|---|---|
| `--color-text` #0A0F1A | `--color-bg` #FFFFFF | Fließtext auf Seite | 19,16:1 | 7:1 | erfüllt |
| `--color-text` #0A0F1A | `--color-surface` #F3F5F8 | Text in Karte | 17,54:1 | 7:1 | erfüllt |
| `--color-text` #0A0F1A | `--color-surface-strong` #E3E8F0 | Text auf Tabellenkopf | 15,57:1 | 7:1 | erfüllt |
| `--color-text-muted` #3A4558 | `--color-bg` #FFFFFF | Hilfetext auf Seite | 9,67:1 | 7:1 | erfüllt |
| `--color-text-muted` #3A4558 | `--color-surface` #F3F5F8 | Hilfetext in Karte | 8,85:1 | 7:1 | erfüllt |
| `--color-on-primary` #FFFFFF | `--color-primary` #0B3D91 | Kopfzeile, Hauptbutton, aktive Navigation | 10,04:1 | 7:1 | erfüllt |
| `--color-on-primary` #FFFFFF | `--color-primary-pressed` #082B66 | Hauptbutton gedrückt | 13,57:1 | 7:1 | erfüllt |
| `--color-primary` #0B3D91 | `--color-bg` #FFFFFF | Zweitbutton auf Seite | 10,04:1 | 7:1 | erfüllt |
| `--color-primary` #0B3D91 | `--color-surface` #F3F5F8 | Zweitbutton in Karte | 9,20:1 | 7:1 | erfüllt |
| `--color-notice-text` #0A0F1A | `--color-notice-bg` #FFF3C4 | Hinweisfläche (Demo-Daten) | 17,21:1 | 7:1 | erfüllt |
| `--color-on-status-ok` #FFFFFF | `--color-status-ok` #0A5C25 | Ampel FLUGBAR | 8,17:1 | 7:1 | erfüllt |
| `--color-on-status-warn` #000000 | `--color-status-warn` #FFC400 | Ampel EINGESCHRÄNKT | 13,15:1 | 7:1 | erfüllt |
| `--color-on-status-bad` #FFFFFF | `--color-status-bad` #B00020 | Ampel NICHT FLUGBAR | 7,33:1 | 7:1 | erfüllt |
| `--color-on-status-unknown` #0A0F1A | `--color-status-unknown` #E3E8F0 | Ampel UNBEKANNT | 15,57:1 | 7:1 | erfüllt |
| `--color-status-border` #000000 | `--color-bg` #FFFFFF | Ampel-Symbol im weißen Kreis | 21,00:1 | 7:1 | erfüllt |
| `--color-line` #1B2535 | `--color-bg` #FFFFFF | Rahmen von Feldern und Karten | 15,41:1 | 3:1 | erfüllt |
| `--color-line` #1B2535 | `--color-surface` #F3F5F8 | Feldrahmen in Karte | 14,11:1 | 3:1 | erfüllt |
| `--color-focus` #9A3D00 | `--color-bg` #FFFFFF | Fokusrahmen auf Seite | 6,90:1 | 3:1 | erfüllt |
| `--color-focus` #9A3D00 | `--color-surface` #F3F5F8 | Fokusrahmen in Karte | 6,32:1 | 3:1 | erfüllt |
| `--color-primary` #0B3D91 | `--color-bg` #FFFFFF | Fläche Hauptbutton | 10,04:1 | 3:1 | erfüllt |
| `--color-notice-line` #7A5B00 | `--color-notice-bg` #FFF3C4 | Rahmen Hinweisfläche | 5,68:1 | 3:1 | erfüllt |
| `--color-status-border` #000000 | `--color-status-warn` #FFC400 | Rahmen Ampel gelb | 13,15:1 | 3:1 | erfüllt |

### Abweichungen vom Prototyp
| Token | Prototyp | Jetzt | Grund |
|---|---|---|---|
| `--color-status-ok` | #0A6B2B | #0A5C25 | Weiß auf #0A6B2B erreicht nur 6,66:1, Ziel 7:1 |
| `--color-focus` | #FF8A00 | #9A3D00 | #FF8A00 auf Weiß erreicht nur 2,36:1, für Fokusrahmen sind 3:1 nötig |

Nicht als Paar geprüft, weil kein Text darauf steht: die Ampelflächen gegen den weißen Seitenhintergrund. Gelb (#FFC400) auf Weiß hat nur etwa 1,6:1. Deshalb hat jede Ampel einen 3 px breiten schwarzen Rahmen (21:1).

## Überarbeitung T-022 (2026-12-17)
- Seitenhintergrund `--color-page` (#E8EEF7) mit weißen Karten (`--color-bg`) und Schatten statt flacher Rahmen. Text auf der Seite 16,4:1, Ortsangaben 9,1:1.
- Überschriften in `--font-family-display`, Zahlen tabellarisch (`tabular-nums`), große Messwerte (2,6 rem).
- Status-Hero (`StatusAmpel`): großer weißer Kreis mit Symbol, Wort in Großbuchstaben, bei „unbekannt“ gestrichelter Rahmen.
- Messwert-Kacheln mit Balken: Füllung = Anteil am Grenzwert, schwarze Marke = Grenzwert. Gelb gestreift, rot kariert, grün voll. Muster zusätzlich zur Farbe.
- 24-h-Verlauf: je Stunde Symbol, Uhrzeit und Böen, die aktuelle Stunde mit Rahmen.
- Die Demo-Seite des Designsystems liegt jetzt unter `/#design`, die App startet auf „Prüfen“.
