# pdc-darts-kalender

PDC Darts Kalender (Majors + European Tour) mit TV-Zeiten für Deutschland.

**Abo-Link (Mac/iPhone-Kalender):**
`webcal://raw.githubusercontent.com/SaschaGrimm/pdc-darts-kalender/main/pdc-darts.ics`

## Aufbau
- `sessions.json` – alle Sessions (eine Zeile im Kalender pro Session, nur konkrete Spielzeiten, keine Ganztagstermine)
- `make_ics.py` – erzeugt daraus `pdc-darts.ics` (`python3 make_ics.py`)

## Pflege-Regeln (für die automatischen Updates)
- Zeiten immer in deutscher Zeit (Europe/Berlin), Format `YYYY-MM-DDTHH:MM`.
- `id` einer bestehenden Session nie ändern (sonst entstehen Doppel-Einträge im Kalender). Neue Sessions bekommen eine neue, eindeutige `id`.
- Paarungen und Ergebnisse gehören in `matches`: Liste von `{"p1": "Luke Littler", "p2": "Christian Kist", "score": ""}` in der Reihenfolge der Order of Play. `details` nur für kurzen Zusatztext (z. B. „Paarungen folgen“), keine Match-Listen.
- Vor einer Session: offizielle Startzeit in `start`/`end`, Paarungen in `matches`; Hinweis „Uhrzeit vorläufig“ aus `note` entfernen, sobald der offizielle Spielplan steht. Platzhalter-Paarungen (z. B. „Littler/Kist“ = Sieger aus Runde 1) durch den echten Namen ersetzen, sobald das Match entschieden ist.
- Nach einer Session: `status` auf `gespielt`, `score` je Match aus Sicht von p1 (Sets bei der WM, z. B. „3:1“; Legs bei anderen Turnieren, z. B. „6:4“), `end` auf das tatsächliche Ende; einen evtl. Hinweis in `details` entfernen.
- `tv` ist eine Liste von Sendern (eine Zeile pro Sender). Titel ohne führendes Emoji speichern – make_ics.py setzt 🎯/✅/🏆/❌ automatisch.
- Sender (`tv`) nur nach Quellen ändern. Ab 2027: SPORT1 = Premier League, Grand Slam, World Masters, UK Open, World Grand Prix, PC Finals, German Darts Open + 4 European-Tour-Events; ProSiebenSat.1/Joyn = European Championship, World Cup, World Matchplay, German Darts Grand Prix, WM ab Dez. 2027; DAZN = alles.
- Nach jeder Änderung `python3 make_ics.py` ausführen und `sessions.json` + `pdc-darts.ics` committen.
