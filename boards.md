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
| USB-C receptacle | about 9.0 × 3.3 mm, on the top side | `usbr_w`, `usbr_h` | typical, measure |
| USB-C sticks out past the board edge | 1.4–1.9 mm (was listed as 0.5 mm) | `usbr_out` | seller drawing, scaled; measure |
| First pin row to the USB-C edge | 1.6 mm | — | seller drawing, scaled |

Top side (components), USB-C up: left column 5, 6, 7, 8, 9, 10, 20, 21; right column 5V, G, 3.3, 4, 3, 2, 1, 0. Seen from the underside the columns swap (this file had them swapped until Dec 2026). The chip antenna is on the end opposite the USB-C: keep it clear of metal and wires. BOOT and RST buttons are next to the USB-C, and the blue LED is on GPIO8.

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
| Front plate | 15.5 × 9 mm | `usb_fl_w`, `usb_fl_h` | seller drawing |
| Total depth, front plate included | 11 mm | `usb_z` | seller drawing |
| Wires | 105 mm, red +5 V, black GND | — | seller drawing |
| Panel cutout | 12.4 × 6.4 mm (the middle size of the presence-sensor fit test) | `usb_w`, `usb_d` | fit test, to confirm |

The same 12.4 × 6.4 mm recess fits the plug end of a normal USB-C cable, so the water-meter case uses it as the recess around the ESP's own port.

## HLK-LD2410C radar

Used in: [presence-sensors](presence-sensors/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Board | 16 × 22 mm | `rad_w`, `rad_h` | datasheet |
| PCB thickness | 1 mm | `rad_t` | seller drawing |
| Height with the header pins | 11 mm | `rad_z` | seller drawing |
| Header | 5 pins, 2.54 mm, along the **22 mm** side, on the component side | — | seller drawing |

Pin order: TX, RX, OUT, GND, VCC. The presence-sensor case v1 has the header drawn along the 16 mm side, so check it against a real board before printing.

## GY-302 (BH1750) light sensor

Used in: [presence-sensors](presence-sensors/)

| Size | Value | Parameter | Source |
|---|---|---|---|
| Board | 13.9 × 18.5 mm | `lux_w`, `lux_h` | seller drawing |
| Light chip centre | centred across, 7.1 mm from the hole end | `lux_chip_y` | seller drawing, scaled, ±0.5 mm |
| Mounting holes | Ø about 3.2 mm, 9 mm apart, 2.5 mm from the end | `lux_hole_d`, `lux_hole_sp` | seller drawing, scaled, ±0.5 mm |
| Pins | 5, 2.54 mm pitch, at the other end | — | standard |

The chip is about 2.2 mm off the board's centre, towards the holes. The `LuxWindow` in the presence-sensor case v1 assumes the centre: check before printing `case-lux.stl`.

## AS5600 magnetic encoder board

| Size | Value | Parameter | Source |
|---|---|---|---|
| Board | 23 × 23 mm | `mag_enc_w` | seller drawing |
| Mounting hole spacing | 17 × 17 mm (3 mm from the edges) | `mag_enc_sp` | seller drawing |
| Mounting hole diameter | about 3.5–4 mm | `mag_enc_d` | seller drawing, scaled; measure |
| Chip | in the board's centre | — | seller drawing |

One side has DIR, SCL, SDA, GPO; the opposite side VCC, OUT, GND. The magnet must be diametrically magnetised: the N52 discs below don't work.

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
| Back holes (4: one in each top corner, one in each bottom lug) | Ø4.5 mm, 20 mm deep | `hole_x`, `hole_zb`, `hole_sp` | depth measured; rest from photos |
| Hole centres from the side edges | 6.7 mm (38.6 mm apart across the back) | `hole_x` | photos, ±1 mm |
| Bottom (lug) hole centre above the body's bottom | 8.5 mm | `hole_zb` | photos, ±1 mm |
| Top hole to bottom hole, same side | 71.6 mm | `hole_sp` | photos, ±1 mm |
| Round feet (front) | Ø8 mm, centres 10.5 mm from the side, 9 mm from the front | `rf_d`, `rf_x`, `rf_y` | photos, ±1 mm |
| Long feet (back) | 4 × 16 mm, centred 5.4 mm from the side, ending 3.5 mm from the back | `bf_w`, `bf_l`, `bf_x`, `bf_y` | photos, ±1 mm |
| Foot height | about 1.5 mm | `foot_h` | estimate |
| Bottom pocket (USB-C inside, plug from behind) | about 34 mm wide, centred, from 15 mm behind the front to the back | — | photos |
| Notch between the back lugs | about 28 × 11 mm, centred | — | photos |

USB-C is on the bottom face, in a recess, with two bumper feet and two screw-hole lugs at the bottom edge. **All the vents are on the back**: the whole back is perforated, with a denser cluster in the upper middle and a round grille lower down (the particle sensor's fan). The front (display) and the sides are plain. Keep the back in open air: don't put it against a plate or a wall. The back has four Ø4.5 mm holes, 20 mm deep: one in each top corner and one in each bottom lug. The USB-C port is on the front wall of the bottom pocket, facing back, so the plug goes in from behind and the cable drops down or leaves through the notch between the lugs. Sizes marked "photos" were scaled from photos against the 52 × 59 × 87 mm body; print a fit test before trusting them.
