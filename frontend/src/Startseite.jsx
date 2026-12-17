// Startseite: Übersicht der Komponenten des Designsystems mit Demo-Daten (T-017).
// Keine echten Wetter-, Geozonen- oder Einsatzdaten.
import React, { useState } from "react";
import {
  AppHeader,
  BottomNav,
  Button,
  Card,
  Hinweis,
  SelectField,
  StatusAmpel,
  StatusChip,
  TextField,
} from "./design/components.jsx";

const DEMO_DROHNEN = [
  { value: "ok", label: "UAV-01 (Demo: alles in Ordnung)" },
  { value: "warn", label: "UAV-02 (Demo: starker Wind)" },
  { value: "bad", label: "UAV-03 (Demo: Wartung überfällig)" },
  { value: "unknown", label: "UAV-04 (Demo: Wetterdaten fehlen)" },
];

const DEMO_GRUND = {
  ok: "Alle Faktoren im grünen Bereich.",
  warn: "Böen nahe am Grenzwert. Bitte sorgfältig abwägen.",
  bad: "Wartung seit 3 Tagen überfällig. Drohne ist gesperrt.",
  unknown: "Wetterdienst nicht erreichbar. Bitte später erneut prüfen.",
};

const DEMO_FAKTOREN = [
  ["ok", "Geozone", "Keine Beschränkung auf der Route."],
  ["warn", "Wetter", "Böen 27 km/h, Grenzwert dieser Drohne 30 km/h."],
  ["bad", "Drohnenstatus", "Wartung fällig seit 14.12. Bitte Wartungstechniker informieren."],
  ["unknown", "Sicht", "Keine aktuellen Daten."],
];

const NAVIGATION = [
  // Einfarbige Textsymbole statt bunter Emojis: kräftig und kontrastreich wie die Schrift.
  // ︎ erzwingt die Text-Darstellung statt Emoji.
  { id: "pruefen", label: "Prüfen", symbol: "✔︎" },
  { id: "einsaetze", label: "Einsätze", symbol: "▦" },
  { id: "wartung", label: "Wartung", symbol: "⚙︎" },
  { id: "protokolle", label: "Protokolle", symbol: "☰" },
];

export default function Startseite() {
  const [auswahl, setAuswahl] = useState("ok");
  const [ergebnis, setErgebnis] = useState(null);
  const [navAktiv, setNavAktiv] = useState("pruefen");

  return (
    <>
      <AppHeader titel="Einsatzplaner Drohnenflug" info="Designsystem · Demo" />
      <main className="ds-main">
        <Hinweis>Übersicht des Designsystems mit erfundenen Demo-Daten. Keine echten Wetter- oder Geozonendaten.</Hinweis>

        <h2>Status-Ampel</h2>
        <p>Jeder Status zeigt Symbol und Wort, nie nur Farbe.</p>
        <div className="ds-stapel" data-testid="ampel-uebersicht">
          {Object.keys(DEMO_GRUND).map((s) => (
            <StatusAmpel key={s} status={s} grund={DEMO_GRUND[s]} />
          ))}
        </div>

        <h2>Status-Marken in Listen</h2>
        <ul className="ds-faktoren">
          {DEMO_FAKTOREN.map(([status, titel, text]) => (
            <li key={titel}>
              <StatusChip status={status} />
              <div>
                <b>{titel}</b>
                {text}
              </div>
            </li>
          ))}
        </ul>

        <h2>Formular in einer Karte</h2>
        <Card titel="Flugbarkeit prüfen (Demo)" as="form" onSubmit={(e) => {
          e.preventDefault();
          setErgebnis(auswahl);
        }}>
          <TextField label="Ort" defaultValue="Übungsgelände Nord" />
          <div className="ds-reihe">
            <TextField label="Datum" type="date" defaultValue="2026-12-18" />
            <SelectField
              label="Zeitfenster"
              optionen={[
                { value: "08", label: "08:00 – 10:00" },
                { value: "10", label: "10:00 – 12:00" },
                { value: "12", label: "12:00 – 14:00" },
              ]}
            />
          </div>
          <SelectField
            label="Drohne"
            hilfe="Die Demo-Drohnen zeigen je einen Ampelzustand."
            optionen={DEMO_DROHNEN}
            value={auswahl}
            onChange={(e) => setAuswahl(e.target.value)}
          />
          <div style={{ marginTop: "var(--space-4)" }}>
            <Button type="submit" breit>
              Prüfen
            </Button>
          </div>
        </Card>
        <div aria-live="polite" data-testid="pruef-ergebnis">
          {ergebnis && (
            <>
              <h2>Ergebnis</h2>
              <StatusAmpel status={ergebnis} grund={DEMO_GRUND[ergebnis]} />
              <p className="ds-quelle">Die App ist eine Entscheidungshilfe. Verantwortlich bleibt der Pilot.</p>
            </>
          )}
        </div>

        <h2>Buttons</h2>
        <div className="ds-stapel">
          <Button breit>Hauptaktion</Button>
          <div className="ds-reihe">
            <Button variante="secondary">Zweitaktion</Button>
            <Button variante="secondary" disabled>
              Nicht verfügbar
            </Button>
          </div>
        </div>
      </main>
      <BottomNav eintraege={NAVIGATION} aktiv={navAktiv} onWahl={setNavAktiv} />
    </>
  );
}
