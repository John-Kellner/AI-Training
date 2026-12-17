// Tests für das Designsystem (T-017, US-15).
import { test, expect } from "@playwright/test";
import { bewerte, kontrast, PAARE, ZIEL_TEXT } from "../src/design/kontrast.js";
import { STATUS } from "../src/design/status.js";

const ANSICHTEN = [
  { name: "Smartphone", width: 375, height: 812 },
  { name: "Tablet", width: 768, height: 1024 },
];

function rgbAusCss(wert) {
  const m = wert.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/);
  return m.slice(1, 4).map(Number);
}

test.describe("Status nie nur über Farbe", () => {
  test("jede Ampel und jede Marke zeigt Symbol und Wort", async ({ page }) => {
    await page.goto("/#design");
    const elemente = page.locator("[data-status]");
    const anzahl = await elemente.count();
    expect(anzahl).toBeGreaterThanOrEqual(8); // 4 Ampeln + 4 Marken

    for (let i = 0; i < anzahl; i++) {
      const el = elemente.nth(i);
      const status = await el.getAttribute("data-status");
      const symbol = el.locator('[data-teil="symbol"]');
      const wort = el.locator('[data-teil="wort"]');
      await expect(symbol).toBeVisible();
      await expect(wort).toBeVisible();
      await expect(symbol).toHaveText(STATUS[status].symbol);
      expect((await wort.innerText()).trim().length).toBeGreaterThan(1);
    }
  });

  test("die Zustände sind ohne Farbe unterscheidbar", async ({ page }) => {
    await page.goto("/#design");
    // Farben entfernen: alles schwarz auf weiß
    await page.addStyleTag({ content: "*{background:#fff !important;color:#000 !important}" });
    const ampeln = page.getByTestId("ampel-uebersicht").locator("[data-status]");
    const texte = await ampeln.evaluateAll((els) =>
      els.map((e) => [e.querySelector('[data-teil="symbol"]').innerText, e.querySelector('[data-teil="wort"]').innerText]),
    );
    expect(texte).toHaveLength(Object.keys(STATUS).length);
    expect(new Set(texte.map((t) => t[0])).size).toBe(texte.length); // Symbole verschieden
    expect(new Set(texte.map((t) => t[1])).size).toBe(texte.length); // Wörter verschieden
  });

  test("Prüfen zeigt das Ergebnis mit Symbol und Wort", async ({ page }) => {
    await page.goto("/#design");
    await page.getByLabel("Drohne").selectOption("bad");
    await page.getByRole("button", { name: "Prüfen" }).click();
    const ergebnis = page.getByTestId("pruef-ergebnis");
    await expect(ergebnis).toContainText("✕");
    await expect(ergebnis).toContainText("NICHT FLUGBAR");
  });
});

for (const ansicht of ANSICHTEN) {
  test.describe(`Touch-Flächen (${ansicht.name})`, () => {
    test.use({ viewport: { width: ansicht.width, height: ansicht.height } });

    test("alle Bedienelemente sind mindestens 52 px groß", async ({ page }) => {
      await page.goto("/#design");
      const ziele = page.locator("button, input, select, a[href], [role=button]");
      const anzahl = await ziele.count();
      expect(anzahl).toBeGreaterThan(0);
      const zuKlein = [];
      for (let i = 0; i < anzahl; i++) {
        const box = await ziele.nth(i).boundingBox();
        if (!box) continue; // nicht sichtbar
        if (box.height < 52 || box.width < 52) {
          zuKlein.push(`${await ziele.nth(i).evaluate((e) => e.outerHTML.slice(0, 80))}: ${box.width}x${box.height}`);
        }
      }
      expect(zuKlein, "zu kleine Touch-Flächen").toEqual([]);
    });

    test("nichts läuft waagerecht über den Rand", async ({ page }) => {
      await page.goto("/#design");
      const zuBreit = await page.evaluate((breite) =>
        [...document.querySelectorAll("body *")]
          .filter((e) => e.getBoundingClientRect().right > breite + 0.5)
          .map((e) => e.className || e.tagName),
      ansicht.width);
      expect(zuBreit).toEqual([]);
    });

    test("Navigation sitzt unten in Daumenreichweite", async ({ page }) => {
      await page.goto("/#design");
      const nav = page.getByRole("navigation", { name: "Hauptnavigation" });
      const box = await nav.boundingBox();
      expect(Math.round(box.y + box.height)).toBe(ansicht.height);
      expect(box.width).toBe(ansicht.width);
      await page.getByRole("link", { name: "Wartung" }).click();
      await expect(page.getByRole("link", { name: "Wartung" })).toHaveAttribute("aria-current", "page");
    });
  });
}

test.describe("Kontrast und helles Design", () => {
  test("alle Token-Paare erreichen ihr Ziel (Text 7:1, Formen 3:1)", async ({ page }) => {
    await page.goto("/#design");
    const namen = [...new Set(PAARE.flatMap(([vg, hg]) => [vg, hg]))];
    const tokens = await page.evaluate((liste) => {
      const stil = getComputedStyle(document.documentElement);
      return Object.fromEntries(liste.map((n) => [n, stil.getPropertyValue(n).trim()]));
    }, namen);
    const verfehlt = bewerte(tokens).filter((e) => !e.ok).map((e) => `${e.vg} auf ${e.hg}: ${e.wert.toFixed(2)}`);
    expect(verfehlt).toEqual([]);
  });

  test("gerenderte Ampeln und Marken haben mindestens 7:1", async ({ page }) => {
    await page.goto("/#design");
    const farben = await page.locator("[data-status]").evaluateAll((els) =>
      els.map((e) => {
        const s = getComputedStyle(e);
        return [s.color, s.backgroundColor];
      }),
    );
    for (const [vg, hg] of farben) {
      expect(kontrast(rgbAusCss(vg), rgbAusCss(hg))).toBeGreaterThanOrEqual(ZIEL_TEXT);
    }
  });

  test("bleibt hell, auch wenn das Gerät Dunkelmodus meldet", async ({ page }) => {
    await page.emulateMedia({ colorScheme: "dark" });
    await page.goto("/#design");
    const hg = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    expect(hg).toBe("rgb(232, 238, 247)"); // --color-page, hell
  });
});
