# Shopping list (for 2 units)

Prices are rough, from November 2026. AliExpress search terms are given rather than links, because listings change often.

## Already have / ordered

| Qty | Item | Notes |
|---|---|---|
| 2 | **Waveshare ESP32-S3-Touch-LCD-2.1** (flat glass version) | Came with an SH1.0 12-pin and an SH1.0 4-pin cable (female Dupont ends) |
| 2 | **Li-pol battery 103450, 3.7 V, 2000 mAh**, ledproff.dk item 32947-0 | 50×34×10 mm. Sold as a spare for the VIDEX VLF-H047Z headlamp, so the plug on the end is probably **not** MX1.25. See below. |

## Must buy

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
| 2 | **LD2410C** mmWave presence sensor | `LD2410C` | €3 | Turn the screen on only when someone is in the kitchen. It sees through plastic, so it can hide inside the case. Needed if you want days on battery. |
| 2 | **AS5600** magnetic angle sensor + small diametric magnet | `AS5600 module` | €2 | For a rotating bezel ring around the screen to change pages, with no contacts. |
| or 2 | **EC11 rotary encoder** with push | `EC11 rotary encoder` | €1 | The simpler alternative to the AS5600 |

## Probably already have

USB-C chargers (5 V / 1 A or more) and USB-C cables, multimeter, soldering iron (also used for the heat-set inserts), Kapton tape, double-sided foam tape.

## Total

- Must buy: about **€45–55**, mostly the filament
- Nice to have: about **€15–20** for both units
