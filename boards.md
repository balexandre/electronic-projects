# Board and part sizes

Sizes to design cases around, so every project's CAD uses the same numbers. In SolidCraft, add them as parameters with the names given here and build the case from those. When a part arrives, measure it with calipers, correct the value here, and mark it **measured**.

Clearances are not included: add them in the case (usually 0.2 mm per side for a board in a pocket).

## ESP32-C3 Super Mini

Used in: [presence-sensors](presence-sensors/), [water-meter-reader](water-meter-reader/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Board width | 18.00 mm | `esp_w` | seller drawing |
| Board length (USB-C end to antenna end) | 22.52 mm | `esp_h` | seller drawing |
| PCB thickness | 1.0 mm | `esp_t` | estimate, measure |
| Pin row spacing (centre to centre) | 15.24 mm (600 mil) | — | seller drawing |
| Pin pitch | 2.54 mm, 8 pins per side | — | standard |
| USB-C receptacle | about 9.0 × 3.3 mm, on the top side, sticks out about 0.5 mm past the board edge | `usbr_w`, `usbr_h` | typical, measure |

Top side, USB-C up: left column 5V, G, 3.3, 4, 3, 2, 1, 0; right column 5, 6, 7, 8, 9, 10, 20, 21. The chip antenna is on the end opposite the USB-C: keep it clear of metal and wires. BOOT and RST buttons are next to the USB-C, and the blue LED is on GPIO8.

## CC1101 module with SMA socket (blue board, 2×4 header)

Used in: [water-meter-reader](water-meter-reader/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Board length (without SMA) | 28 mm | `cc_l` | seller listing, approx. |
| Board width | 15 mm | `cc_w` | seller listing, approx. |
| Length with the SMA socket | 38 mm | — | seller listing, approx. |
| PCB thickness | 1.6 mm | `cc_t` | estimate, measure |
| SMA socket thread | 1/4"-36, 6.35 mm | `sma_d` | SMA standard |
| SMA base, board edge to where the thread starts | about 4 mm | `sma_base` | estimate, measure |
| Header | 2×4, 2.54 mm, pins pointing down at the end opposite the SMA | — | listing photo |

The SMA socket's centre is in the plane of the board. Two mounting holes sit at the SMA end.

## USB-C panel socket, 2-pin, snap-groove

Used in: [presence-sensors](presence-sensors/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Panel cutout | 12.4 × 6.4 mm (the middle size of the presence-sensor fit test) | `usb_w`, `usb_d` | fit test, to confirm |

The same 12.4 × 6.4 mm recess fits the plug end of a normal USB-C cable, so the water-meter case uses it as the recess around the ESP's own port.

## HLK-LD2410C radar

Used in: [presence-sensors](presence-sensors/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Board | 16 × 22 mm | `rad_w`, `rad_h` | datasheet |

## N52 magnet 8 × 3 mm

Used in: [presence-sensors](presence-sensors/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Pocket diameter | 8.3 mm (8.0 magnet + 0.3) | `mag_d` | presence-sensor case |
| Pocket depth | 3.0 mm or more | — | — |

## IKEA VINDSTYRKA air quality sensor

Used in: [attic-sensor](attic-sensor/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Width | 52 mm | `s_w` | IKEA spec, measure |
| Depth (front display to back) | 59 mm | `s_d` | IKEA spec, measure |
| Height | 87 mm | `s_h` | IKEA spec, measure |
| USB-C plug overmold, cable | about 12 × 7 mm, 4 mm cable | — | typical cable, measure yours |

USB-C is on the bottom face, in a recess, with two bumper feet and two screw-hole lugs at the bottom edge. **All the vents are on the back**: the whole back is perforated, with a denser cluster in the upper middle and a round grille lower down (the particle sensor's fan). The front (display) and the sides are plain. Keep the back in open air: don't put it against a plate or a wall. The back also has a hole in each top corner.
