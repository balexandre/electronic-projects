# Open decisions

Each section lists the options and a recommendation (⭐). When you decide, write it in the **Decided** line so the next person (or AI) knows.

## 1. Power

| Option | How it works | Battery life off power | Effort |
|---|---|---|---|
| A. USB cable only | Board's USB-C to a charger | — | None |
| **B. Charging dock ⭐** | Magnetic pogo pins in the wall/table mount; the battery takes over when you lift it off | ~8–12 h screen on; it's back on the dock most of the time | Medium |
| C. Battery + presence wake | A PIR (AM312, tens of µA) wakes the screen only when someone is in the kitchen; screen off at night. Not the LD2410C: at about 80 mA it alone would empty a 2000 mAh cell in about a day, so it only makes sense on the dock. | ~3–7 days (to confirm by measuring) | Medium (works together with B) |
| D. Qi wireless | Qi coil in the back, Qi pad in the mount | Same as B | Medium; warmer and less efficient than pogo |

Recommendation: **B**, and add **C** later if you want it off the dock for days.

**Decided:** _

## 2. Firmware

| Option | Good | Less good |
|---|---|---|
| **PlatformIO + Arduino + LVGL ⭐** | Full control over the round graphics (rings, arcs); Waveshare demos for this board use Arduino + LVGL | More code for Wi-Fi setup, OTA updates, settings |
| ESPHome (with LVGL) | Wi-Fi, OTA updates and Home Assistant for free; YAML | Custom ring charts are harder; less control |
| ESP-IDF + LVGL | Most control and the lowest power | Most work |

Recommendation: **PlatformIO + Arduino + LVGL**. Start from Waveshare's LVGL demo for this board, because the display (RGB interface) and touch setup is the hardest part to get right from scratch.

**Decided:** _

## 3. Data: what the device downloads

| Option | How | Good | Less good |
|---|---|---|---|
| A. Read `prices.json` directly | `https://balexandre.github.io/hourly-electricity-price/data/prices.json` (~4.6 KB) | Works today, no changes needed | No wind data; the device has to work out the current hour etc. |
| **B. New `display.json` ⭐** | The hourly-electricity-price GitHub Action also writes a small file made for the display, with wind included | One small file, all the logic stays on the server | One change in the other repo |
| C. Pre-rendered image | The Action draws the screen as a PNG; the device only shows it | Change the design without reflashing | No touch pages; bigger download |

Recommendation: start with **A** to get going, then move to **B** when adding wind. Details in [data.md](data.md).

**Decided:** _

## 4. Changing pages

| Option | Notes |
|---|---|
| Touch swipe | Free, already on the board. Awkward with wet or floury hands. |
| Auto-rotate | Cycle every ~10 s. Works with no input at all. |
| **Rotating bezel (AS5600) ⭐** | Printed ring around the glass with a magnet in it. Looks like a real product. |
| EC11 encoder on the side | Simplest physical knob |

Recommendation: **touch + auto-rotate** first (no extra parts), add the **bezel** in the enclosure phase.

**Decided:** _

## 5. Mounting

**Magnetic back + swappable printed bases ⭐**: wall plate (keyhole slots, hidden cable), table stand (15–20° tilt, weighted), fridge (magnets only). The pogo contacts sit in the wall plate and the table stand. See [enclosure.md](enclosure.md).

**Decided:** leaning towards the **side of a kitchen cabinet**: a printed cabinet plate with magnets (VHB tape or small screws), plus the table stand. Not final.

## 6. The second unit

Same hardware. Ideas: a second display in another room (same firmware, different default page), or a different project entirely.

**Decided:** _
