# Screens

480×480, round. Colours match the web page: **green** below 2.1, **yellow** below 3.2, **red** above (DKK/kWh, total price).

The idea that suits a round screen best: **a 24-hour clock face**, with the hours as coloured segments around the edge.

## Pages

| # | Page | What's on it |
|---|---|---|
| 1 | **Now** (home) | Price in large digits, background or ring in the tier colour, "until 17:00" (when the tier changes), small clock |
| 2 | **Today's ring** | 24 segments around the edge coloured by tier, a hand for "now", past hours dimmed, today's min/max in the centre |
| 3 | **Next 6 hours** | 6 bars or arcs with price, cheapest hour marked |
| 4 | **Tomorrow** | Same ring as page 2. Before ~13:20: "Tomorrow's prices ~13:20" |
| 5 | **Wind** | Inner ring: wind forecast per hour; outer ring: price, so "windy = cheap" is visible at a glance |
| 6 | **Best time** | "Dishwasher / washing machine: start at 13:00 (3 h, avg 2.05)" |

## Behaviour

- Always comes back to page 1 after ~30 s without input.
- Optional auto-rotate through the pages every ~10 s.
- Dim at night or when the room is dark (BH1750), off when nobody is in the kitchen (LD2410C).
- Small icons: Wi-Fi missing, data older than 2 hours, battery low, charging.
- If the data is out of date, show the last known prices greyed out rather than nothing.

## Sketch: page 1

```
        ╭──────────────╮
     ╭──   ● ● ● ● ●   ──╮      ← outer ring: next hours in tier colours
   ╭─                      ─╮
   │        14:23           │
   │                        │
   │        2.48            │   ← large, in tier colour
   │       DKK/kWh          │
   │                        │
   │   yellow until 17:00   │
   ╰─                      ─╯
     ╰──                ──╯
        ╰──────────────╯
```
