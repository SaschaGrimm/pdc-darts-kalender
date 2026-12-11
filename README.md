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
- Vor einer Session: genaue Startzeit und Paarungen (Order of Play) in `details` eintragen, `start`/`end` korrigieren, Hinweis „Uhrzeit vorläufig“ aus `note` entfernen, sobald der offizielle Spielplan steht.
- Nach einer Session: `status` auf `gespielt`, Ergebnisse in `details` (eine Zeile pro Match, z. B. `Littler 3:1 Kist`), `end` auf das tatsächliche Ende.
- Sender (`tv`) nur nach Quellen ändern. Ab 2027: SPORT1 = Premier League, Grand Slam, World Masters, UK Open, World Grand Prix, PC Finals, German Darts Open + 4 European-Tour-Events; ProSiebenSat.1/Joyn = European Championship, World Cup, World Matchplay, German Darts Grand Prix, WM ab Dez. 2027; DAZN = alles.
- Nach jeder Änderung `python3 make_ics.py` ausführen und `sessions.json` + `pdc-darts.ics` committen.
