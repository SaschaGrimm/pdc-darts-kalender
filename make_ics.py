#!/usr/bin/env python3
"""Erzeugt pdc-darts.ics aus sessions.json.

Felder je Session:
  id, title, start, end (lokale Zeit Europe/Berlin, "YYYY-MM-DDTHH:MM"),
  location, tv, note, status ("geplant" | "gespielt" | "abgesagt"), details (Paarungen/Ergebnisse, Zeilen mit \n)
"""
import json, datetime as dt, pathlib

HERE = pathlib.Path(__file__).parent
sessions = json.loads((HERE / "sessions.json").read_text(encoding="utf-8"))

VTZ = [
    "BEGIN:VTIMEZONE", "TZID:Europe/Berlin",
    "BEGIN:DAYLIGHT", "TZOFFSETFROM:+0100", "TZOFFSETTO:+0200", "TZNAME:CEST",
    "DTSTART:19700329T020000", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU", "END:DAYLIGHT",
    "BEGIN:STANDARD", "TZOFFSETFROM:+0200", "TZOFFSETTO:+0100", "TZNAME:CET",
    "DTSTART:19701025T030000", "RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU", "END:STANDARD",
    "END:VTIMEZONE",
]

def esc(t):
    return (t.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n"))

def fold(line):
    out, cur = [], b""
    for ch in line:
        cb = ch.encode("utf-8")
        if len(cur) + len(cb) > (75 if not out else 74):
            out.append(cur); cur = b""
        cur += cb
    out.append(cur)
    return "\r\n ".join(x.decode("utf-8") for x in out)

def ts(s):
    return dt.datetime.fromisoformat(s).strftime("%Y%m%dT%H%M%S")

now = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//SaschaGrimm//PDC Darts//DE", "CALSCALE:GREGORIAN",
         "METHOD:PUBLISH", "X-WR-CALNAME:PDC Darts", "X-WR-TIMEZONE:Europe/Berlin",
         "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H"] + VTZ
for s in sorted(sessions, key=lambda x: x["start"]):
    title = s["title"]
    if s.get("status") == "gespielt" and not title.startswith("✅"):
        title = "✅ " + title
    if s.get("status") == "abgesagt":
        title = "❌ " + title
    desc = ""
    if s.get("details"):
        desc += s["details"].strip() + "\n\n"
    desc += "TV/Stream (DE): " + s["tv"]
    if s.get("note"):
        desc += "\n" + s["note"]
    lines += ["BEGIN:VEVENT", f"UID:{s['id']}@pdc-darts-saschagrimm", f"DTSTAMP:{now}",
              f"DTSTART;TZID=Europe/Berlin:{ts(s['start'])}", f"DTEND;TZID=Europe/Berlin:{ts(s['end'])}",
              "TRANSP:OPAQUE", f"SUMMARY:{esc(title)}", f"LOCATION:{esc(s['location'])}",
              f"DESCRIPTION:{esc(desc)}", "END:VEVENT"]
lines.append("END:VCALENDAR")
(HERE / "pdc-darts.ics").write_text("\r\n".join(fold(l) for l in lines) + "\r\n", encoding="utf-8", newline="")
print(f"{len(sessions)} Sessions -> pdc-darts.ics")
