// Grundkomponenten des Designsystems (T-017). Styles: design/components.css.
import React, { useId } from "react";
import { statusInfo } from "./status.js";

export function AppHeader({ titel, info }) {
  return (
    <header className="ds-header">
      <div className="ds-header__innen">
        <div className="ds-header__marke">
          <svg className="ds-header__logo" viewBox="0 0 40 40" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <circle cx="20" cy="20" r="4.5" />
            <path d="M16 16l-7-7M24 16l7-7M16 24l-7 7M24 24l7 7" />
            <circle cx="8" cy="8" r="4" />
            <circle cx="32" cy="8" r="4" />
            <circle cx="8" cy="32" r="4" />
            <circle cx="32" cy="32" r="4" />
          </svg>
          <h1 className="ds-header__titel">{titel}</h1>
        </div>
        {info && <span className="ds-header__info">{info}</span>}
      </div>
    </header>
  );
}

/** variante: "primary" (Hauptaktion, 60 px hoch) oder "secondary" (52 px). */
export function Button({ variante = "primary", breit = false, type = "button", children, ...rest }) {
  const klassen = ["ds-button", `ds-button--${variante}`, breit && "ds-button--breit"].filter(Boolean).join(" ");
  return (
    <button type={type} className={klassen} {...rest}>
      {children}
    </button>
  );
}

function Feld({ label, hilfe, id, children }) {
  return (
    <div className="ds-feld">
      <label className="ds-feld__label" htmlFor={id}>
        {label}
      </label>
      {children}
      {hilfe && (
        <p className="ds-feld__hilfe" id={`${id}-hilfe`}>
          {hilfe}
        </p>
      )}
    </div>
  );
}

export function TextField({ label, hilfe, id, ...rest }) {
  const autoId = useId();
  const feldId = id ?? autoId;
  return (
    <Feld label={label} hilfe={hilfe} id={feldId}>
      <input id={feldId} className="ds-input" aria-describedby={hilfe ? `${feldId}-hilfe` : undefined} {...rest} />
    </Feld>
  );
}

/** optionen: [{ value, label }] */
export function SelectField({ label, hilfe, id, optionen, ...rest }) {
  const autoId = useId();
  const feldId = id ?? autoId;
  return (
    <Feld label={label} hilfe={hilfe} id={feldId}>
      <select id={feldId} className="ds-input ds-select" aria-describedby={hilfe ? `${feldId}-hilfe` : undefined} {...rest}>
        {optionen.map((o) => (
          <option key={o.value} value={o.value}>
            {o.label}
          </option>
        ))}
      </select>
    </Feld>
  );
}

export function Card({ titel, as: Tag = "section", children, ...rest }) {
  return (
    <Tag className="ds-card" {...rest}>
      {titel && <h3 className="ds-card__titel">{titel}</h3>}
      {children}
    </Tag>
  );
}

/** Hinweisfläche, z. B. für Demo-Daten oder den Verantwortungshinweis. */
export function Hinweis({ children }) {
  return (
    <p className="ds-hinweis" role="note">
      {children}
    </p>
  );
}

/**
 * Große Ampel. Zeigt immer Symbol und Wort; das Wort kommt aus STATUS und
 * kann nicht weggelassen werden. `grund` erklärt die Bewertung.
 */
export function StatusAmpel({ status, grund }) {
  const info = statusInfo(status);
  return (
    <div className={`ds-ampel ds-ampel--${status} ds-status--${status}`} data-status={status}>
      <span className="ds-ampel__symbol" aria-hidden="true" data-teil="symbol">
        {info.symbol}
      </span>
      <div className="ds-ampel__text">
        <div className="ds-ampel__wort" data-teil="wort">
          {info.wort}
        </div>
        {grund && <div className="ds-ampel__grund">{grund}</div>}
      </div>
    </div>
  );
}

/** Kleine Statusmarke für Listen und Tabellen; Symbol und Kurzwort. */
export function StatusChip({ status, wort }) {
  const info = statusInfo(status);
  return (
    <span className={`ds-chip ds-status--${status}`} data-status={status}>
      <span aria-hidden="true" data-teil="symbol">
        {info.symbol}
      </span>{" "}
      <span data-teil="wort">{wort || info.kurz}</span>
    </span>
  );
}

/** Navigation unten in Daumenreichweite. eintraege: [{ id, label, symbol }] */
export function BottomNav({ eintraege, aktiv, onWahl }) {
  return (
    <nav className="ds-nav" aria-label="Hauptnavigation">
      {eintraege.map((e) => (
        <a
          key={e.id}
          href={`#${e.id}`}
          className="ds-nav__eintrag"
          aria-current={e.id === aktiv ? "page" : undefined}
          onClick={(ev) => {
            if (onWahl) {
              ev.preventDefault();
              onWahl(e.id);
            }
          }}
        >
          <span className="ds-nav__symbol" aria-hidden="true">
            {e.symbol}
          </span>
          {e.label}
        </a>
      ))}
    </nav>
  );
}
