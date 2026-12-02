# Hardware

## The board: Waveshare ESP32-S3-Touch-LCD-2.1

- ESP32-S3 (R8: 8 MB PSRAM), 16 MB flash, Wi-Fi + Bluetooth
- 2.1" round IPS, 480×480, 262K colours, capacitive touch (flat glass version)
- **Battery socket: MX1.25 2-pin, 3.7 V Li-ion/Li-po, charges from USB-C**
- SH1.0 12-pin and SH1.0 4-pin expansion sockets (cables included)
- Also on board: TF card slot, motion sensor (IMU), I/O expander, buttons

Official docs, drawings and demo code: <https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-2.1>

> ⚠️ The pin numbers, which pins the 4-pin socket uses, the charge current, and whether there is a battery-voltage pin all **need checking on the wiki's schematic** before wiring anything. Write the answers here.

| To check on the schematic | Answer |
|---|---|
| 4-pin SH1.0 socket: I2C or UART? Which GPIOs? | |
| 12-pin SH1.0 socket: which GPIOs, 3.3 V / 5 V? | |
| Battery voltage readable on an ADC pin? Which one? | |
| VBUS (5 V from USB) pad or test point for the pogo charging wires? | |
| Charger chip and charge current | |
| What the buttons do (BOOT / RESET / power?) | |
| Board diameter and thickness (from the outline drawing) | |

## Battery: 103450, 2000 mAh

- 50×34×10 mm, 3.7 V Li-pol, from ledproff.dk (item 32947-0)
- The board's socket is **MX1.25 2-pin**, and the battery was sold for a headlamp, so its plug is very likely different.

**Fitting the plug:**
1. Look under the yellow tape at the battery's top edge for a small circuit board. That is the **protection circuit** (overcharge and short-circuit). If there isn't one, don't use the cell inside a case.
2. Cut the battery's plug off **one wire at a time**, so the two wires never touch.
3. Solder an MX1.25 pigtail on, with heat-shrink on each wire.
4. **Check with a multimeter before plugging in:** the `+` pin of the plug must go to the `+` pad next to the board's battery socket (it's printed on the board or shown in the schematic).

**What to expect:** the screen with its backlight on draws roughly 150–250 mA, so 2000 mAh is about 8–12 hours with the screen always on. The battery is for moving it around and for days of use with presence wake, not for weeks. See [options.md](options.md#1-power).

**In the case:** give the battery its own compartment, away from the screen and the ESP32 (both get warm), with about 1 mm of space around it, because LiPo cells swell a little with age. Hold it with foam tape, never clamp it with screws.

## Optional sensors

| Sensor | Bus | Connects to | Use |
|---|---|---|---|
| BH1750 | I2C, 3.3 V | 4-pin SH1.0 cable (if that socket is I2C) | Auto-brightness, screen off when the room is dark |
| LD2410C | UART, **5 V supply**, 3.3 V logic | 12-pin SH1.0 cable: 5 V, GND, TX, RX | Screen on only when someone is in the kitchen |
| AS5600 | I2C, 3.3 V | Same I2C bus as the BH1750 (different addresses) | Rotating bezel to change pages |
| EC11 encoder | 2 GPIO + 1 for push | 12-pin SH1.0 cable | Simpler knob alternative |

## Charging dock (if you choose it)

```
USB-C charger ─► USB-C breakout in the mount ─► pogo half (mount) ═╗ magnets line them up
                                                                   ║
             board VBUS / 5 V  ◄─ pogo half (device back) ◄────────╝
                    │
              board's charger ─► MX1.25 ─► 103450 battery
```

- Use the board's **own** charger by feeding 5 V into its VBUS. Don't add a second charger module.
- Add a **Schottky diode** (e.g. SS14) in the 5 V line on the device side if the VBUS pad also connects to the USB-C port. This stops the board's USB-C from back-feeding into the exposed pogo pins.
- Put the pogo pins so that `+` cannot touch `−` if the device is put on the mount rotated. Use a magnet pattern that only fits one way, or a centre pin + ring.
