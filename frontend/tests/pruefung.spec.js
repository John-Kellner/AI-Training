// Seite "Prüfen" (T-021, T-022) mit nachgebildeter Schnittstelle: kein Netz nötig.
import { test, expect } from "@playwright/test";

const PROFILE = [
  { bezeichnung: "TEST-MC-S", bauart: "multicopter", grenzwerte: { wind_max_kmh: 30, boeen_max_kmh: 38 } },
  { bezeichnung: "TEST-MC-M", bauart: "multicopter", grenzwerte: { wind_max_kmh: 40, boeen_max_kmh: 50 } },
];

function antwort(ort, status = "ok") {
  const f = (id, titel, wert, einheit, grenzwert, anteil, s) => ({ id, titel, wert, einheit, grenzwert, anteil, status: s, text: `${titel} ${s}` });
  const jetzt = Date.now();
  return {
    ort: { name: ort, region: "Bayern", land: "Deutschland", lat: 47.8, lon: 12.1, hoehe_m: 448 },
    weitere_treffer: [{ index: 0, name: ort, region: "Bayern" }, { index: 1, name: ort, region: "Hessen" }],
    profil: "TEST-MC-S",
    quelle: { name: "DWD Test", station: "Teststation", entfernung_km: 4.2, messzeit: new Date(jetzt).toISOString(), abgerufen: new Date(jetzt).toISOString() },
    aktuell: { bedingung: "dry", bewoelkung_prozent: 40, luftdruck_hpa: 1015 },
    gesamt: { status, grund: status === "ok" ? "Alle Wetterfaktoren im grünen Bereich." : "Wind: Wind über dem Grenzwert dieser Drohne." },
    faktoren: [
      f("wind", "Wind", status === "ok" ? 5 : 35, "km/h", "max. 30 km/h", status === "ok" ? 0.17 : 1.17, status),
      f("boeen", "Böen", 10, "km/h", "max. 38 km/h", 0.26, "ok"),
      f("niederschlag", "Niederschlag", 0, "mm/h", "kein Niederschlag", null, "ok"),
      f("temperatur", "Temperatur", 8, "°C", "-10 bis 40 °C", null, "ok"),
      f("sicht", "Sicht", 20, "km", "min. 1 km", 0.05, "ok"),
    ],
    verlauf: Array.from({ length: 24 }, (_, i) => ({
      zeit: new Date(Math.floor(jetzt / 3600_000) * 3600_000 + i * 3600_000).toISOString(),
      status: i < 3 || i > 5 ? "ok" : "bad", grund: "x", bedingung: "dry", temperatur_c: 8, wind_kmh: 5, boeen_kmh: 10, niederschlag_mm_h: 0,
    })),
  };
}

async function nachbilden(page, { status = "ok", code = 200 } = {}) {
  const anfragen = [];
  await page.route("**/api/wetter/profile", (r) => r.fulfill({ json: PROFILE }));
  await page.route("**/api/wetter/pruefung**", (r) => {
    const url = new URL(r.request().url());
    anfragen.push(url.searchParams.get("ort"));
    if (code !== 200) return r.fulfill({ status: code, json: { detail: code === 404 ? "Ort nicht gefunden: Xyz" : "Wetterdienst nicht erreichbar. Status unbekannt." } });
    return r.fulfill({ json: antwort(url.searchParams.get("ort"), status) });
  });
  return anfragen;
}

test("Ortseingabe zeigt Live-Wetter mit Ampel, Faktoren und Verlauf", async ({ page }) => {
  const anfragen = await nachbilden(page);
  await page.goto("/");
  await expect(page.getByTestId("ortsname")).toHaveText("Rosenheim");
  await page.getByLabel("Ort").fill("Garmisch");
  await page.getByRole("button", { name: "Prüfen" }).click();
  await expect(page.getByTestId("ortsname")).toHaveText("Garmisch");
  expect(anfragen).toContain("Garmisch");
  await expect(page.getByTestId("live")).toContainText("Live");
  await expect(page.getByTestId("pruef-ergebnis")).toContainText("FLUGBAR");
  await expect(page.locator('[data-testid^="faktor-"]')).toHaveCount(5);
  await expect(page.getByTestId("fenster")).toContainText("Längstes flugbares Fenster");
  await expect(page.locator("[data-status-stunde]")).toHaveCount(24);
  await expect(page.getByText("Teststation")).toBeVisible();
});

test("roter Faktor macht die Ampel rot, mit Symbol und Wort", async ({ page }) => {
  await nachbilden(page, { status: "bad" });
  await page.goto("/");
  const ergebnis = page.getByTestId("pruef-ergebnis");
  await expect(ergebnis).toContainText("NICHT FLUGBAR");
  await expect(ergebnis).toContainText("✕");
  await expect(page.getByTestId("faktor-wind")).toContainText("GESPERRT");
});

test("Ausfall der Wetterquelle zeigt UNBEKANNT, nie FLUGBAR", async ({ page }) => {
  await nachbilden(page, { code: 502 });
  await page.goto("/");
  const ergebnis = page.getByTestId("pruef-ergebnis");
  await expect(ergebnis).toContainText("UNBEKANNT");
  await expect(ergebnis).not.toContainText("FLUGBAR");
});

test("unbekannter Ort zeigt einen Hinweis", async ({ page }) => {
  await nachbilden(page, { code: 404 });
  await page.goto("/");
  await expect(page.getByRole("note")).toContainText("Ort nicht gefunden");
});

for (const [name, w, h] of [["Smartphone", 375, 812], ["Tablet", 768, 1024]]) {
  test(`Prüfseite läuft in ${name}-Ansicht nicht über den Rand`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    await nachbilden(page, { status: "bad" });
    await page.goto("/");
    await expect(page.getByTestId("ortsname")).toBeVisible();
    const zuBreit = await page.evaluate((b) =>
      [...document.querySelectorAll("body *")]
        .filter((e) => !e.closest(".pr-verlauf") && e.getBoundingClientRect().right > b + 0.5)
        .map((e) => e.className || e.tagName), w);
    expect(zuBreit).toEqual([]);
    const klein = await page.evaluate(() =>
      [...document.querySelectorAll("button, input, select, a[href]")]
        .filter((e) => e.type !== "radio" && (e.getBoundingClientRect().height < 51.5 || e.getBoundingClientRect().width < 51.5))
        .map((e) => e.outerHTML.slice(0, 60)));
    expect(klein).toEqual([]);
    await page.screenshot({ path: `test-results/pruefung-${name}.png`, fullPage: true });
  });
}
