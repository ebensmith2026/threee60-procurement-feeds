# Three|E 60 procurement feeds

RSS feeds of open DMV procurement opportunities, five per jurisdiction, focused on consulting, professional services, construction and IT.

- DC: `dc.xml`
- Maryland: `md.xml`
- Northern Virginia: `va.xml`

Each item lists the solicitation number, title, closing date and a direct link to the bid.

## DMV business events

- Events: `events.xml`. Networking, legislative sessions and hearings, and contracting outreach and matchmaking in the DC region, up to 5 per category, each with a thumbnail.
- Source data: `events/events.json`. Rebuild with `python3 events/build_events.py`. Past events are dropped automatically.
