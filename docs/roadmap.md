# Roadmap

Each phase ends with something that works. Tick boxes as you go.

## Phase 0 — Buy
- [ ] Order the "must buy" items from [shopping-list.md](shopping-list.md)
- [ ] Order the "nice to have" items you want
- [ ] Fill in the "to check" table in [hardware.md](hardware.md) from the Waveshare schematic

## Phase 1 — Board alive (USB only)
- [ ] Install VS Code + PlatformIO (or Arduino IDE)
- [ ] Download Waveshare's demo code for ESP32-S3-Touch-LCD-2.1 from the wiki
- [ ] Flash the LVGL demo; screen and touch work
- [ ] Copy the minimum display + touch setup into `firmware/`
- [ ] Commit

## Phase 2 — Show real prices
- [ ] Wi-Fi connect (credentials in a `secrets.h` that is **not** committed; see `.gitignore`)
- [ ] NTP time, timezone `CET-1CEST,M3.5.0,M10.5.0/3`
- [ ] Download and parse `prices.json` (ArduinoJson)
- [ ] Page 1 "Now": price, tier colour, "until HH:00"
- [ ] Download schedule from [data.md](data.md#when-to-download)

## Phase 3 — All pages
- [ ] Page 2 today's ring, page 3 next hours, page 4 tomorrow, page 6 best time
- [ ] Swipe between pages, back to page 1 after 30 s
- [ ] Status icons: no Wi-Fi, old data
- [ ] OTA updates (so you don't need to take it off the wall to flash it)

## Phase 4 — Wind (change in the hourly-electricity-price repo)
- [ ] Confirm the Energi Data Service dataset and fields
- [ ] Action writes `data/display.json` with wind (format in [data.md](data.md))
- [ ] Device switches to `display.json`; page 5 wind

## Phase 5 — Battery
- [ ] Check the battery has its protection circuit; solder the MX1.25 pigtail; check polarity
- [ ] Battery level on screen (if there's a battery ADC pin)
- [ ] Screen dimming and night mode; deep/light sleep when idle
- [ ] Optional: LD2410C presence wake, BH1750 auto-brightness
- [ ] Measure: current with screen on, screen off, sleeping. Write the numbers in hardware.md

## Phase 6 — Case and dock
- [ ] Measure the board ([enclosure.md](enclosure.md#measurements-to-collect))
- [ ] Body + bezel + magnetic back; test print
- [ ] Wall plate and table stand with pogo charging
- [ ] Optional: rotating bezel with AS5600
- [ ] Mount in the kitchen 🎉
