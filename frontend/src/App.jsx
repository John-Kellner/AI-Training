// Rahmen der App: Kopfzeile, Navigation, Seitenwahl. "#design" zeigt die Demo des Designsystems (T-017).
import React, { useEffect, useState } from "react";
import { AppHeader, BottomNav, Card } from "./design/components.jsx";
import Pruefung from "./Pruefung.jsx";
import Startseite from "./Startseite.jsx";

const NAVIGATION = [
  // Einfarbige Textsymbole statt bunter Emojis; ︎ erzwingt die Textdarstellung.
  { id: "pruefen", label: "Prüfen", symbol: "✔︎" },
  { id: "einsaetze", label: "Einsätze", symbol: "▦" },
  { id: "wartung", label: "Wartung", symbol: "⚙︎" },
  { id: "protokolle", label: "Protokolle", symbol: "☰" },
];

const NOCH_NICHT = {
  einsaetze: ["Einsätze", "Einsatzplanung mit Konflikterkennung kommt mit Ticket T-012."],
  wartung: ["Wartung", "Wartungsintervalle und Sperre kommen mit den Tickets T-005 und T-006."],
  protokolle: ["Protokolle", "Das automatische Flugprotokoll kommt mit Ticket T-014."],
};

function hashSeite() {
  return window.location.hash.replace("#", "") || "pruefen";
}

export default function App() {
  const [seite, setSeite] = useState(hashSeite());
  useEffect(() => {
    const f = () => setSeite(hashSeite());
    window.addEventListener("hashchange", f);
    return () => window.removeEventListener("hashchange", f);
  }, []);

  if (seite === "design") return <Startseite />;

  const aktiv = NAVIGATION.some((n) => n.id === seite) ? seite : "pruefen";
  return (
    <>
      <AppHeader titel="Einsatzplaner Drohnenflug" info="Entscheidungshilfe" />
      <main className="ds-main">
        {aktiv === "pruefen" ? (
          <Pruefung />
        ) : (
          <Card titel={NOCH_NICHT[aktiv][0]}>
            <p>{NOCH_NICHT[aktiv][1]}</p>
          </Card>
        )}
      </main>
      <BottomNav eintraege={NAVIGATION} aktiv={aktiv} onWahl={(id) => { window.location.hash = id; }} />
    </>
  );
}
