# Context for AI assistants

This repo holds several DIY electronics projects, one folder each. The root `README.md` has the project table, so read it first, then the project's own `README.md` and its `CLAUDE.md` if it has one.

- `kitchen-display/`: ESP32-S3 round display for Danish electricity prices. See `kitchen-display/CLAUDE.md`.
- `meter-led-reader/`: battery Zigbee LED pulse reader for the main meter (nRF52840, ZHA Metering cluster). The design is in `meter-led-reader/led-reader.html`.
- `presence-sensors/`: ESPHome room sensors (ESP32-C3 Super Mini + LD2410C radar + BH1750 lux) for light automations. The shared config is `presence-sensors/firmware/presence-sensor.yaml`, with one small file per room.

Conventions:
- A new project gets its own folder with a `README.md` (a status table plus "where things are"), and a row in the root README table.
- Keep docs short, and update a project's status table when a step is done.
- The repo is public: no secrets (use `secrets.h`, `secrets.yaml` or `.env`, which are git-ignored), no IP addresses, people's names or exact home location.
