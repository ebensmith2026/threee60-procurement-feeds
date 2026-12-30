"""Make 1200x630 thumbnail cards from organizer logos in images/logos/src/.
Each event with "logo_file" in events.json gets images/logos/<id>.png, and
its "logo" field is set to that hosted card. Needs google-chrome."""
import json, os, subprocess, tempfile, hashlib
from datetime import date
BASE = "https://raw.githubusercontent.com/ebensmith2026/threee60-procurement-feeds/main/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "events/events.json")))
for ev in data["events"]:
    if not ev.get("logo_file"):
        continue
    d = date.fromisoformat(ev["date"])
    when = f"{d.strftime('%b')} {d.day}, {d.year}"
    panel = ev.get("logo_bg", "#ffffff")
    src = "file://" + os.path.join(ROOT, "images/logos/src", ev["logo_file"])
    html = f"""<html><body style="margin:0;width:1200px;height:630px;background:#0A2747;font-family:Inter,Arial,sans-serif;overflow:hidden">
<div style="height:14px;background:#E5AC2C"></div>
<div style="margin:46px 60px 0;height:400px;border-radius:18px;background:{panel};display:flex;align-items:center;justify-content:center;border:2px solid rgba(229,172,44,.5)">
<img src="{src}" style="width:780px;height:{ev.get("logo_h", 260)}px;object-fit:contain"></div>
<div style="margin:34px 64px 0;display:flex;justify-content:space-between;align-items:center;color:#fff">
<span style="color:#E5AC2C;font-weight:800;letter-spacing:4px;font-size:30px">{ev['category'].upper()}</span>
<span style="font-weight:700;font-size:34px">{when}</span>
<span style="font-size:24px;opacity:.85">THREE|E 60 <span style="color:#E5AC2C">EVENTS</span></span></div></body></html>"""
    slug = ev["logo_file"].rsplit(".", 1)[0] + "-" + hashlib.md5((ev["date"] + ev["title"]).encode()).hexdigest()[:6]
    out = os.path.join(ROOT, "images/logos", slug + ".png")
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html)
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1200,630", f"--screenshot={out}", "file://" + f.name], check=True, capture_output=True)
    ev["logo"] = BASE + "images/logos/" + slug + ".png"
    print(out)
json.dump(data, open(os.path.join(ROOT, "events/events.json"), "w"), indent=1)
