# Context for AI assistants

This folder (`kitchen-display/`) is a kitchen display for Danish hourly electricity prices and wind forecast, on a **Waveshare ESP32-S3-Touch-LCD-2.1** (round 480×480 IPS, touch, ESP32-S3 with 8 MB PSRAM, MX1.25 battery socket with charger). The owner has 2 boards and 2 × 103450 2000 mAh Li-pol cells. They solder, and are getting a 3D printer.

- Read `README.md` (status table) and `docs/roadmap.md` (checklist) first to see where things stand.
- Decisions and their recommendations are in `docs/options.md`; respect anything marked **Decided**.
- Data comes from the sister repo `balexandre/hourly-electricity-price`, published at `https://balexandre.github.io/hourly-electricity-price/data/prices.json`. Format in `docs/data.md`. Prices are total DKK/kWh incl. tariffs and VAT, DK2; tiers green < 2.1 ≤ yellow < 3.2 ≤ red, already computed by the server.
- Wind forecast is not added yet; the plan is a `display.json` written by the sister repo's GitHub Action, from Energi Data Service.
- Times are Copenhagen local; tomorrow's prices appear ~13:20.
- Never commit Wi-Fi credentials; they go in `firmware/**/secrets.h` (git-ignored).
- Board pinouts are **not** filled in yet in `docs/hardware.md`; check Waveshare's wiki schematic rather than guessing.
- Keep docs short and update the status table and roadmap checkboxes when a step is done.
