// Seite "Prüfen" (T-021): Ortseingabe, Live-Wetter vom Backend, Ampel je Faktor, 24-h-Verlauf.
import React, { useCallback, useEffect, useRef, useState } from "react";
import { Button, Card, Hinweis, StatusAmpel, StatusChip, TextField } from "./design/components.jsx";
import { statusInfo } from "./design/status.js";
import "./pruefung.css";

const AUFFRISCHEN_MS = 5 * 60 * 1000;
const ZEITZONE = "Europe/Berlin";
const uhrzeit = new Intl.DateTimeFormat("de-DE", { timeZone: ZEITZONE, hour: "2-digit", minute: "2-digit" });
const stundeNur = new Intl.DateTimeFormat("de-DE", { timeZone: ZEITZONE, hour: "2-digit" });
const tag = new Intl.DateTimeFormat("de-DE", { timeZone: ZEITZONE, weekday: "short", day: "2-digit", month: "2-digit" });

const BEDINGUNG = {
  dry: "trocken", fog: "Nebel", rain: "Regen", sleet: "Schneeregen", snow: "Schnee",
  hail: "Hagel", thunderstorm: "Gewitter",
};

const ICONS = {
  wind: "M4 8h9.5a2.5 2.5 0 1 0-2.3-3.3M3 12h15.5a2.5 2.5 0 1 1-2.3 3.3M5 16h5a2.5 2.5 0 1 1-2.3 3.3",
  boeen: "M2 12h4l3-7 5 14 3-7h5",
  niederschlag: "M7 15a4 4 0 0 1-.5-7.97A5.5 5.5 0 0 1 17 6.5a3.5 3.5 0 0 1 .5 7M8 19l1-2M12 21l1-2M16 19l1-2",
  temperatur: "M10 14V5a2 2 0 1 1 4 0v9a4 4 0 1 1-4 0z",
  sicht: "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z",
};

function Icon({ name }) {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d={ICONS[name]} />
    </svg>
  );
}

const zahl = (w) => (w === null || w === undefined ? "–" : String(w).replace(".", ","));

function Kachel({ f }) {
  const breite = f.anteil === null || f.anteil === undefined ? (f.status === "bad" ? 100 : 0) : Math.min(100, f.anteil * 100);
  return (
    <article className="pr-kachel" data-testid={`faktor-${f.id}`}>
      <div className="pr-kachel__kopf">
        <span className="pr-kachel__titel">
          <Icon name={f.id} />
          {f.titel}
        </span>
        <StatusChip status={f.status} />
      </div>
      <div>
        <span className="pr-kachel__wert" data-testid="wert">{zahl(f.wert)}</span>
        <span className="pr-kachel__einheit">{f.einheit}</span>
      </div>
      {f.anteil !== null && f.anteil !== undefined && (
        <div className="pr-balken" role="img" aria-label={`${Math.round(f.anteil * 100)} Prozent des Grenzwerts`}>
          <div className="pr-balken__fuell" data-status={f.status} style={{ width: `${breite}%` }} />
          <div className="pr-balken__grenze" />
        </div>
      )}
      <div className="pr-kachel__grenze">Grenzwert: {f.grenzwert}</div>
      <p className="pr-kachel__text">{f.text}</p>
    </article>
  );
}

function laengstesFenster(verlauf) {
  let beste = null;
  let aktuell = null;
  verlauf.forEach((h, i) => {
    if (h.status === "ok") {
      aktuell = aktuell ? { ...aktuell, ende: i } : { start: i, ende: i };
      if (!beste || aktuell.ende - aktuell.start > beste.ende - beste.start) beste = aktuell;
    } else {
      aktuell = null;
    }
  });
  if (!beste) return "In den nächsten 24 Stunden gibt es kein durchgehend flugbares Fenster.";
  const tagNur = new Intl.DateTimeFormat("de-DE", { timeZone: ZEITZONE, year: "numeric", month: "numeric", day: "numeric" });
  const heute = tagNur.format(new Date());
  const mitTag = (d) => (tagNur.format(d) === heute ? "" : tagNur.format(d) === tagNur.format(new Date(Date.now() + 86400_000)) ? "morgen " : `${tag.format(d)} `);
  const startZeit = new Date(verlauf[beste.start].zeit);
  const endZeit = new Date(new Date(verlauf[beste.ende].zeit).getTime() + 3600_000);
  const von = mitTag(startZeit) + uhrzeit.format(startZeit);
  const bis = (tagNur.format(endZeit) === tagNur.format(startZeit) ? "" : mitTag(endZeit)) + uhrzeit.format(endZeit);
  const std = beste.ende - beste.start + 1;
  return `Längstes flugbares Fenster: ${von} bis ${bis} Uhr (${std} ${std === 1 ? "Stunde" : "Stunden"}).`;
}

function Verlauf({ verlauf }) {
  if (!verlauf.length) return <p>Für diesen Ort liegt gerade keine Vorhersage vor.</p>;
  return (
    <>
      <p className="pr-fenster" data-testid="fenster">{laengstesFenster(verlauf)}</p>
      <ol className="pr-verlauf" aria-label="Flugbarkeit der nächsten 24 Stunden">
        {verlauf.map((h, i) => {
          const info = statusInfo(h.status);
          const d = new Date(h.zeit);
          return (
            <li key={h.zeit} className="pr-stunde" data-jetzt={i === 0} data-status-stunde={h.status}
              title={`${tag.format(d)} ${uhrzeit.format(d)}: ${info.wort}. ${h.grund}`}>
              <div className="pr-stunde__zeit">{stundeNur.format(d)}</div>
              <div className={`pr-stunde__status ds-status--${h.status}`}>
                <span aria-hidden="true">{info.symbol}</span>
                <span className="sr-only" style={{ position: "absolute", left: -9999 }}>{info.wort}</span>
              </div>
              <div className="pr-stunde__wind">{zahl(Math.round(h.boeen_kmh ?? h.wind_kmh ?? 0))}</div>
            </li>
          );
        })}
      </ol>
      <p className="ds-quelle">Zahl unter der Stunde: Böen in km/h. Stunde mit Rahmen: jetzt. Uhrzeiten in Ortszeit.</p>
    </>
  );
}

export default function Pruefung() {
  const gespeichert = typeof localStorage !== "undefined" ? localStorage.getItem("ort") : null;
  const [eingabe, setEingabe] = useState(gespeichert || "Rosenheim");
  const [profile, setProfile] = useState([]);
  const [profil, setProfil] = useState("TEST-MC-S");
  const [anfrage, setAnfrage] = useState({ ort: gespeichert || "Rosenheim", treffer: 0 });
  const [daten, setDaten] = useState(null);
  const [laeuft, setLaeuft] = useState(false);
  const [fehler, setFehler] = useState(null);
  const [vor, setVor] = useState(0);
  const abbruch = useRef(null);

  useEffect(() => {
    fetch("/api/wetter/profile")
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
      .then((liste) => {
        setProfile(liste);
        setProfil((p) => (liste.some((x) => x.bezeichnung === p) ? p : liste[0]?.bezeichnung));
      })
      .catch(() => setFehler({ art: "backend", text: "Das Backend ist nicht erreichbar. Starten mit: infra\\dev.ps1 backend" }));
  }, []);

  const lade = useCallback(async () => {
    if (!profil) return;
    abbruch.current?.abort();
    const ac = new AbortController();
    abbruch.current = ac;
    setLaeuft(true);
    try {
      const url = `/api/wetter/pruefung?ort=${encodeURIComponent(anfrage.ort)}&profil=${encodeURIComponent(profil)}&treffer=${anfrage.treffer}`;
      const r = await fetch(url, { signal: ac.signal });
      const body = await r.json().catch(() => ({}));
      if (!r.ok) {
        setDaten(null);
        setFehler({ art: r.status === 404 ? "ort" : "quelle", text: body.detail || "Unbekannter Fehler" });
      } else {
        setDaten(body);
        setFehler(null);
        setVor(Date.now());
        localStorage.setItem("ort", anfrage.ort);
      }
    } catch (e) {
      if (e.name === "AbortError") return;
      setDaten(null);
      setFehler({ art: "quelle", text: "Keine Verbindung zum Backend. Status unbekannt." });
    } finally {
      if (abbruch.current === ac) setLaeuft(false);
    }
  }, [anfrage, profil]);

  useEffect(() => {
    lade();
    const t = setInterval(lade, AUFFRISCHEN_MS);
    return () => clearInterval(t);
  }, [lade]);

  const [, setTakt] = useState(0);
  useEffect(() => {
    const t = setInterval(() => setTakt((x) => x + 1), 30_000);
    return () => clearInterval(t);
  }, []);
  const minuten = vor ? Math.max(0, Math.round((Date.now() - vor) / 60_000)) : null;

  const absenden = (e) => {
    e.preventDefault();
    const ort = eingabe.trim();
    if (ort.length >= 2) setAnfrage({ ort, treffer: 0 });
  };

  return (
    <>
      <Card titel="Wo möchtest du fliegen?" as="form" onSubmit={absenden}>
        <div className="pr-suche">
          <div className="pr-suchzeile">
            <TextField label="Ort" value={eingabe} onChange={(e) => setEingabe(e.target.value)} placeholder="z. B. Rosenheim"
              autoComplete="off" enterKeyHint="search" hilfe="Orte in Deutschland. Die Wetterdaten kommen vom Deutschen Wetterdienst." />
            <Button type="submit" disabled={laeuft && !daten}>{laeuft ? "Lade …" : "Prüfen"}</Button>
          </div>
          <fieldset className="pr-profile">
            <legend>Drohnenprofil (Testwerte)</legend>
            {profile.map((p) => (
              <label key={p.bezeichnung} className="pr-profil">
                <input type="radio" name="profil" value={p.bezeichnung} checked={profil === p.bezeichnung}
                  onChange={() => setProfil(p.bezeichnung)} />
                <span className="pr-profil__karte">
                  <span className="pr-profil__name">{p.bezeichnung}</span>
                  <span className="pr-profil__klein">Wind max. {p.grenzwerte.wind_max_kmh} km/h</span>
                  <span className="pr-profil__klein">Böen max. {p.grenzwerte.boeen_max_kmh} km/h</span>
                </span>
              </label>
            ))}
          </fieldset>
        </div>
      </Card>

      <div aria-live="polite" data-testid="pruef-ergebnis">
        {fehler && fehler.art === "ort" && (
          <div style={{ marginTop: "var(--space-5)" }}><Hinweis>{fehler.text}. Bitte Schreibweise prüfen.</Hinweis></div>
        )}
        {fehler && fehler.art !== "ort" && (
          <div style={{ marginTop: "var(--space-5)" }}>
            <StatusAmpel status="unknown" grund={fehler.text} />
          </div>
        )}
        {!daten && !fehler && <div className="pr-skelett" style={{ marginTop: "var(--space-5)" }}>Wetterdaten werden geladen …</div>}

        {daten && (
          <>
            <div className="pr-ort">
              <div>
                <h2 data-testid="ortsname">{daten.ort.name}</h2>
                <div className="pr-ort__info">{daten.ort.region}{daten.ort.hoehe_m != null && ` · ${Math.round(daten.ort.hoehe_m)} m ü. NN`}</div>
              </div>
              <span className="pr-live" data-testid="live">
                <span className="pr-live__punkt" aria-hidden="true" />
                Live · {minuten === 0 ? "gerade eben" : `vor ${minuten} Min.`} · aktualisiert alle 5 Min.
              </span>
            </div>

            {daten.weitere_treffer.length > 1 && (
              <div className="pr-treffer" style={{ marginBottom: "var(--space-3)" }}>
                <span className="pr-treffer__label">Meintest du einen anderen Ort?</span>
                {daten.weitere_treffer.slice(0, 4).map((t) => (
                  <Button key={t.index} variante="secondary" aria-pressed={t.index === anfrage.treffer}
                    onClick={() => setAnfrage({ ort: anfrage.ort, treffer: t.index })}>
                    {t.name}, {t.region.split(",").pop().trim()}
                  </Button>
                ))}
              </div>
            )}

            <StatusAmpel status={daten.gesamt.status} grund={`${daten.gesamt.grund}`} />

            <div className="pr-kacheln">
              {daten.faktoren.map((f) => <Kachel key={f.id} f={f} />)}
            </div>

            <Card titel="Die nächsten 24 Stunden">
              <Verlauf verlauf={daten.verlauf} />
            </Card>

            <Card titel="Quelle und Stand">
              <dl className="pr-quelle">
                <dt>Quelle</dt>
                <dd>{daten.quelle.name}. Messstation {daten.quelle.station}{daten.quelle.entfernung_km != null && `, ${zahl(daten.quelle.entfernung_km)} km vom Ort`}.</dd>
                <dt>Messung</dt>
                <dd>{tag.format(new Date(daten.quelle.messzeit))}, {uhrzeit.format(new Date(daten.quelle.messzeit))} Uhr</dd>
                <dt>Abgerufen</dt>
                <dd>{uhrzeit.format(new Date(daten.quelle.abgerufen))} Uhr</dd>
                <dt>Aktuelle Lage</dt>
                <dd>{BEDINGUNG[daten.aktuell.bedingung] ?? "keine Angabe"}, Bewölkung {zahl(daten.aktuell.bewoelkung_prozent)} %, Luftdruck {zahl(daten.aktuell.luftdruck_hpa)} hPa</dd>
              </dl>
              <p className="ds-quelle">
                Grenzwerte sind erfundene Testwerte (E-016). Geozonen, Wartung und Qualifikation sind in dieser Prüfung noch nicht enthalten.
                Die App ist eine Entscheidungshilfe. Verantwortlich bleibt der Pilot.
              </p>
            </Card>
          </>
        )}
      </div>
    </>
  );
}
