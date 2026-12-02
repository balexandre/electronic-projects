# Kitchen Electricity Display

A round 2.1" display for the kitchen that shows the electricity price right now, the coming hours, tomorrow (once it's published, around 13:20) and the wind forecast, because in Denmark more wind means cheaper power.

It reads the data that [hourly-electricity-price](https://github.com/balexandre/hourly-electricity-price) already publishes:
`https://balexandre.github.io/hourly-electricity-price/data/prices.json`

Two units are planned: one for the kitchen, one spare for another project.

## Status

| Step | State |
|---|---|
| Choose hardware | ✅ Done: Waveshare ESP32-S3-Touch-LCD-2.1 (have 2) |
| Choose battery | ✅ Done: 2× 103450 2000 mAh Li-pol (ledproff.dk 32947-0) |
| Buy the rest | ⬜ See [docs/shopping-list.md](docs/shopping-list.md) |
| Decide the open options | ⬜ See [docs/options.md](docs/options.md) |
| Firmware: first pixels on screen | ⬜ |
| Firmware: Wi-Fi + read prices.json | ⬜ |
| Firmware: pages + navigation | ⬜ |
| Add wind forecast to the data | ⬜ (change in the hourly-electricity-price repo) |
| Battery + charging dock | ⬜ |
| 3D-printed case and mounts | ⬜ |

## Where things are

| File | What's in it |
|---|---|
| [docs/shopping-list.md](docs/shopping-list.md) | What to buy, what's already bought |
| [docs/hardware.md](docs/hardware.md) | The board, the battery, how everything connects |
| [docs/options.md](docs/options.md) | Decisions still open, with a recommendation for each |
| [docs/data.md](docs/data.md) | Where the prices and the wind forecast come from, and the JSON format |
| [docs/screens.md](docs/screens.md) | The pages to show, and how to move between them |
| [docs/enclosure.md](docs/enclosure.md) | 3D-printed case, mounts and charging dock |
| [docs/roadmap.md](docs/roadmap.md) | Step-by-step plan, in order, with a checklist |
| [CLAUDE.md](CLAUDE.md) | Short context for an AI assistant picking this up |
| `firmware/` | Firmware (empty for now) |
| `enclosure/` | CAD and STL files (empty for now) |

## Next step

1. Order what's left from [the shopping list](docs/shopping-list.md).
2. While waiting: make the bare board show a test screen over USB ([roadmap, phase 1](docs/roadmap.md#phase-1--board-alive-usb-only)).
