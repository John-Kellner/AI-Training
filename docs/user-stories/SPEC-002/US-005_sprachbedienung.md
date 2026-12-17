+++
id = "US-005"
spec = "SPEC-002"
titel = "Feldmodus per Sprache bedienen"
prioritaet = "Mittel"
story_points = 8
sprint = "Sprint 3"
komponente = "frontend"
labels = ["feldmodus", "sprache"]
anforderungen = ["A4"]

[[aufgaben]]
titel = "Spracherkennung im Browser für die Befehlsliste"
komponente = "frontend"
story_points = 5

[[aufgaben]]
titel = "Sichtbare/hörbare Bestätigung und Notfall-Sprung"
komponente = "ux"
story_points = 3
+++

## User Story
Als **Fernpilotin** möchte ich **im Feldmodus Befehle wie „Punkt erledigt“ oder „Notfall“ sprechen**, damit **ich die App mit Handschuhen bedienen kann**.

## Akzeptanzkriterien
- **AK1:** Gegeben der Feldmodus mit aktivem Mikrofon, wenn ich „Punkt erledigt“ sage, dann wird der aktuelle Checklistenpunkt abgehakt und die Aktion angesagt und angezeigt.
- **AK2:** Gegeben der Feldmodus, wenn ich „Notfall“ sage, dann öffnet sich innerhalb von 1 Sekunde die Notfallprozedur.
- **AK3:** Gegeben ein Befehl wird nicht erkannt, wenn ich spreche, dann erscheint „Nicht verstanden“ und es wird nichts ausgeführt.
- **AK4:** Gegeben die Sprachbedienung ist aktiv, wenn ich sie nutze, dann läuft die Erkennung lokal im Browser (`processLocally`) und es werden keine Audiodaten gespeichert oder übertragen.
- **AK5:** Gegeben der Browser bietet keine lokale Spracherkennung für Deutsch, wenn ich den Feldmodus öffne, dann bleibt das Mikrofon aus, ein Hinweis nennt den Grund und ein Eingabefeld „Sprachbefehl eintippen“ ersetzt die Spracheingabe.
- **AK6:** Gegeben ein Test mit je 20 Ansagen pro Befehl im Freien und mit Handschuhen, wenn die Befehle gesprochen werden, dann werden mindestens 90 % richtig erkannt.

## Hinweise
Datenschutz: Verarbeitung nur im Browser (Rahmenbedingung der Spec).

Machbarkeit (SMART-A): Die Web Speech API erkennt standardmäßig serverseitig. Lokal und offline geht es nur mit `processLocally` und einem Sprachpaket; Edge dokumentiert Deutsch (de-DE), für Chrome vorab in einem kurzen Spike prüfen. AK5 sichert den Fall ohne lokale Erkennung ab.

AK5 am 17.12.2026 an die Umsetzung in v4 angepasst (Entscheidung Ben).
