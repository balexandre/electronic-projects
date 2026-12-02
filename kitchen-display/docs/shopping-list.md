# Shopping list (for 2 units)

Prices are rough, from November 2026. AliExpress search terms are given rather than links, because listings change often.

## Already have / ordered

| Qty | Item | Notes |
|---|---|---|
| 2 | **Waveshare ESP32-S3-Touch-LCD-2.1** (flat glass version) | Came with an SH1.0 12-pin and an SH1.0 4-pin cable (female Dupont ends) |
| 2 | **Li-pol battery 103450, 3.7 V, 2000 mAh**, ledproff.dk item 32947-0 | 50×34×10 mm. Sold as a spare for the VIDEX VLF-H047Z headlamp, so the plug on the end is probably **not** MX1.25. See below. |

## December 2026 order (Amazon.de)

These cover most of "Must buy" and "Nice to have" below. The full list, including parts for other projects, is in [../../parts.md](../../parts.md).

| Item on the order | Covers | Check when it arrives |
|---|---|---|
| MX1.25 2-pin plug + socket with 150 mm wires, 20 sets (sold as "Micro JST MX 1.25") | MX1.25 pigtail ✅ | Fits the board's battery socket. Solder red to the `+` marked on the board, not by wire colour. |
| USB-C female, 2-pin, snap-groove, 3 A, 12 pcs | USB-C power breakouts ✅ | A USB-C to USB-C charger must give 5 V. If it doesn't, the CC resistors are missing. |
| N52 magnets 8 × 3 mm, 80 pcs | Magnets ✅ | — |
| ruthex M2 heat-set inserts RX-M2x4, 70 pcs | M2 inserts ✅ | **Screws are not included**, see below. |
| BH1750 (GY-302), 6 pcs | Light sensor ✅ (2 here, 4 spare) | Address 0x23, I2C at 3.3 V. |
| LD2410C mmWave presence sensor | Presence sensor ✅ | Check whether the pack has 1 or 2. It needs a **5 V** supply and draws about 80 mA, so use it only on the dock (see [options.md](options.md#1-power)). |
| 2× LiPo 103450 "3000 mAh", PCM, 1.25 mm 2-pin plug | Spare/alternative cells | A 103450 cell is normally about 2000 mAh, so the 3000 is probably optimistic. **Check the plug polarity** against the board before plugging it in, because these are often reversed. |

## Still to buy for this project

| Qty | Item | AliExpress search | ~Price |
|---|---|---|---|
| 4 pairs | Magnetic pogo connector, 2 pin | `magnetic pogo pin connector 2P` | €8 |
| 1 kit | M2 screws, 4–10 mm (for the inserts) | `M2 screw kit` | €4 |
| 1 spool | PETG (or ASA) filament | — | €20 |
| 1 | Heat-shrink assortment, if you have none | `heat shrink tube kit` | €3 |
| 2 | AM312 mini PIR, only for the battery wake (option C) | `AM312 PIR` | €2 |
| later | AS5600 + diametric magnet, or EC11 encoder | see "Nice to have" | — |

## Must buy (original plan)

| Qty | Item | AliExpress search | ~Price | Why |
|---|---|---|---|---|
| 1 pack (10) | **MX1.25 2-pin plug with wires** (pigtail) | `MX1.25 2pin connector cable 100mm` | €2 | The board's battery socket is MX1.25 2-pin. Cut the battery's own plug off and solder this on, red to `+`. |
| 1 | **Heat-shrink tube** assortment | `heat shrink tube kit` | €3 | Insulate the soldered battery wires. Skip it if you already have some. |
| 1 spool | **PETG filament** (or ASA) | — | €20 | For the case. PLA softens at 55–60 °C, too low for a kitchen. |
| 1 kit | **M2 heat-set inserts + M2 screws** | `M2 heat set insert brass kit` + `M2 screw kit` | €6 | Screws you can open and close many times |
| 1 pack (30+) | **Neodymium magnets 8×3 mm, N52** (10×3 also fine) | `neodymium magnet 8x3mm N52` | €4 | Magnetic back that snaps onto the mounts / fridge. Use 6 per device with 8×3, 4 with 10×3. |
| 4 pairs | **Magnetic pogo connector, 2 pin** | `magnetic pogo pin connector 2P` | €2/pair | Charging contacts between the device and its mount (2 devices + 2 mounts) |
| 4 | **USB-C female breakout, power only (2-pin)** | `USB type-C female 2pin power breakout` | €1 each | Power input for each printed mount. The 2-pin ones already have the 5.1 kΩ resistors, so any USB-C charger gives 5 V. |

If you only want it on USB for now: skip the pogo connectors and USB-C breakouts, and use the board's own USB-C port.

## Nice to have (per unit)

| Qty | Item | AliExpress search | ~Price | Why |
|---|---|---|---|---|
| 2 | **BH1750** light sensor | `BH1750 module` | €2 | Dim the screen automatically, and turn it off when the kitchen is dark. Connects with the included 4-pin SH1.0 cable (I2C). |
| 2 | **LD2410C** mmWave presence sensor | `LD2410C` | €3 | Turn the screen on only when someone is in the kitchen. It sees through plastic, so it can hide inside the case. Needs 5 V and draws about 80 mA, so use it on the dock only; for days on battery use a PIR (AM312) instead. |
| 2 | **AS5600** magnetic angle sensor + small diametric magnet | `AS5600 module` | €2 | For a rotating bezel ring around the screen to change pages, with no contacts. |
| or 2 | **EC11 rotary encoder** with push | `EC11 rotary encoder` | €1 | The simpler alternative to the AS5600 |

## Probably already have

USB-C chargers (5 V / 1 A or more) and USB-C cables, multimeter, soldering iron (also used for the heat-set inserts), Kapton tape, double-sided foam tape.

## Total

- Must buy: about **€45–55**, mostly the filament
- Nice to have: about **€15–20** for both units
