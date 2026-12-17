// Ampelzustände. Jeder Zustand hat ein eigenes Symbol UND ein eigenes Wort,
// damit er ohne Farbe erkennbar ist (US-15: Status nie nur über Farbe).
export const STATUS = {
  ok: { symbol: "✔", wort: "FLUGBAR", kurz: "OK" },
  warn: { symbol: "!", wort: "EINGESCHRÄNKT", kurz: "ACHTUNG" },
  bad: { symbol: "✕", wort: "NICHT FLUGBAR", kurz: "GESPERRT" },
  unknown: { symbol: "?", wort: "UNBEKANNT", kurz: "UNBEKANNT" },
};

export function statusInfo(status) {
  const info = STATUS[status];
  if (!info) throw new Error(`Unbekannter Ampelstatus: ${status}`);
  return info;
}
