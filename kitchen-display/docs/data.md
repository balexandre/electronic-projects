# Data

## Prices: available now

The hourly-electricity-price repo's GitHub Action fetches prices from stromligning.dk and publishes them on GitHub Pages:

```
https://balexandre.github.io/hourly-electricity-price/data/prices.json
```

- About 4.6 KB, public, no key.
- Prices are the **total price including tariffs and VAT**, product "Andel Energi TimeEnergi", price area **DK2**, in DKK/kWh.
- Tomorrow's prices are usually there by **~13:20** (Copenhagen time). Before that, `tomorrow` is missing or empty.
- The tiers (`green` / `yellow` / `red`) are already worked out on the server, so the device doesn't need the thresholds.

Format (shortened):

```json
{
  "updatedAt": "2026-11-09T12:15:30.323Z",
  "product": "Andel Energi TimeEnergi",
  "priceArea": "DK2",
  "unit": "DKK/kWh",
  "thresholds": { "low": 2.1, "high": 3.2 },
  "today":    { "date": "2026-11-09", "hours": [ { "hour": 0, "price": 2.7659, "tier": "yellow" }, "…24 entries" ] },
  "tomorrow": { "date": "2026-11-10", "hours": [ "…" ] },
  "charging": { "…": "Tesla charging plan, not needed by the display" }
}
```

Notes:
- `hour` is the **Copenhagen local hour** (0–23). Set the device clock with NTP and timezone `CET-1CEST,M3.5.0,M10.5.0/3`.
- On the days the clocks change there may be 23 or 25 entries. Check how the server handles those days before relying on exactly 24.

## When to download

- At start-up.
- Every hour at **:01**, to be sure.
- Every 15 minutes between **13:00 and 15:00** until `tomorrow` shows up.
- Between downloads, the device redraws from memory (the "now" marker moves every hour).

## Wind forecast: to add

Source: **Energi Data Service** (Energinet), free, no key. <https://www.energidataservice.dk>

- Dataset: hourly forecasts, probably named **`Forecasts_Hour`**: onshore and offshore wind production forecast in MW, per price area (DK1/DK2), day-ahead. **Check the exact dataset name and fields on the site.**
- Use **DK1 + DK2 together** for the wind picture (prices follow the whole Nordic/German market more than local wind), or only DK2 to match the prices. Try both and see which matches the prices better.
- Plan: fetch it in the hourly-electricity-price Action, at the same time as the prices.

## Proposed `display.json` (option B in options.md)

Written by the hourly-electricity-price Action next to `prices.json`. Small and ready to draw:

```json
{
  "updatedAt": "2026-11-09T12:15:30Z",
  "unit": "DKK/kWh",
  "today": {
    "date": "2026-11-09",
    "price": [2.77, 2.69, "…24 values"],
    "tier":  ["y", "y", "…24 values, g/y/r"],
    "windMW": [1450, 1620, "…24 values"]
  },
  "tomorrow": null,
  "cheapest": { "day": "today", "from": 13, "hours": 3, "avg": 2.05 },
  "windMax": 5000
}
```

- `tomorrow` stays `null` until it's published, and has the same shape as `today` after that.
- `cheapest` is the best 3-hour window that is still ahead (for the dishwasher / washing machine page).
- `windMax` scales the wind ring the same way every day (installed capacity, or the maximum seen).
- Short arrays keep parsing on the ESP32 small and fast.
