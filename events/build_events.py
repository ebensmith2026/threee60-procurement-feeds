"""Build events.xml from events/events.json.
Rules: drop events that have ended, keep the 5 soonest per category,
use the organizer logo, else the event image, else the category thumbnail."""
import json, sys, hashlib
from datetime import date, datetime, timezone
from email.utils import format_datetime
from xml.sax.saxutils import escape as e
BASE = "https://raw.githubusercontent.com/ebensmith2026/threee60-procurement-feeds/main/"
CAP = 5
today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
data = json.load(open("events/events.json"))
now = format_datetime(datetime.now(timezone.utc))
by = {}
for ev in sorted(data["events"], key=lambda x: x["date"]):
    end = ev.get("end_date", ev["date"])
    if date.fromisoformat(end) < today:
        continue
    by.setdefault(ev["category"], [])
    if len(by[ev["category"]]) < CAP:
        by[ev["category"]].append(ev)
items = sorted([x for v in by.values() for x in v], key=lambda x: x["date"])
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/" xmlns:atom="http://www.w3.org/2005/Atom">',
       '<channel>', '<title>DMV Business Events | Three|E 60</title>', '<link>https://threee60.com</link>',
       f'<atom:link href="{BASE}events.xml" rel="self" type="application/rss+xml"/>',
       '<description>Upcoming business networking, legislative sessions and business policy hearings, and subcontractor matchmaking and outreach events in the DC metropolitan region. Up to 5 per category. Compiled by Three|E 60 News; confirm details with the organizer.</description>',
       '<language>en-us</language>', f'<lastBuildDate>{now}</lastBuildDate>']
for ev in items:
    d = date.fromisoformat(ev["date"])
    title = f"{d.strftime('%b')} {d.day}: {ev['title']}"
    img = ev.get("logo") or ev.get("image") or f"{BASE}images/events-{ev["category"].lower()}.png"
    gid = "threee60-events-" + hashlib.md5((ev["date"] + ev["title"]).encode()).hexdigest()[:12]
    out.append(f'<item><title>{e(title)}</title><link>{e(ev["link"])}</link><guid isPermaLink="false">{gid}</guid>'
               f'<category>{ev["category"]}</category><pubDate>{now}</pubDate>'
               f'<description>{e(chr(60)+"img src=" + chr(34) + img + chr(34) + " alt=" + chr(34) + chr(34) + "/" + chr(62) + ev["description"])}</description>'
               f'<media:thumbnail url="{e(img)}"/><media:content url="{e(img)}" medium="image"/></item>')
out += ['</channel>', '</rss>']
open("events.xml", "w").write("\n".join(out) + "\n")
print({k: len(v) for k, v in by.items()})
