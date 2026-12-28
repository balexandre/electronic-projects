# Ordering the board (JLCPCB)

> Not the current plan: the ready-made Stick C6 was ordered instead, see [../README.md](../README.md).

The board is r00tat's **eBUS-C6 v2.2** from [r00tat/homeassistant-vaillant-ebus](https://github.com/r00tat/homeassistant-vaillant-ebus/tree/5ecbac44e57415bf01627582eb8aec317aed041f/hardware/v2). It has the eBUS front-end, an ESP32-C6-WROOM-1-N8 module, USB-C, RESET/BOOT buttons, RX/TX/status LEDs and test pads, all on one 32 × 80.8 mm board. JLCPCB solders all of it.

The layout is used as is. Only the parts list changes: three resistor values, from the [simulation](../diy-board.md#simulation).

| Ref | r00tat v2.2 | Here | LCSC | Why |
|---|---|---|---|---|
| R1 | 4.7 kΩ (C23162) | **2.2 kΩ** | C4190 (basic, already on the board as R4) | Shorter stretch of sent 0 bits |
| R6 | 220 kΩ (C22961) | **240 kΩ** | C4197 (extended, +$3 once) | RX threshold stays out of the 0 band over tolerances |
| R12 | 270 Ω (C22966) | **560 Ω** | C23204 (basic) | Less overdrive of U1, half the GPIO current |

Same footprints (0603) and positions, so the Gerbers and the placement file (CPL) are unchanged.

## Files

| File | Where |
|---|---|
| Gerbers | [ebus-c6-v2.2-gerber.zip](https://github.com/r00tat/homeassistant-vaillant-ebus/raw/5ecbac44e57415bf01627582eb8aec317aed041f/hardware/v2/manufacturing/ebus-c6-v2.2-gerber.zip) (r00tat's repo, pinned to the commit checked here) |
| BOM | [ebus-c6-v2.2-bom-jlc-tuned.csv](ebus-c6-v2.2-bom-jlc-tuned.csv) (**this one**, not r00tat's) |
| CPL | [ebus-c6-v2.2-cpl-jlc.csv](ebus-c6-v2.2-cpl-jlc.csv) (copy of r00tat's, unchanged) |

Stock on 3 Dec 2026: every line in stock, all "Economic and Standard". Lowest: the ESP32-C6 module U3 (1,868) and VD3 (2,144). Stock moves fast, so check again before ordering.

## Order settings

Mostly r00tat's settings ([their ordering prompt](https://github.com/r00tat/homeassistant-vaillant-ebus/blob/5ecbac44e57415bf01627582eb8aec317aed041f/hardware/v2/manufacturing/jlcpcb-prompt.md) has the full walk-through, including a table of where pin 1 of each part should be in the placement preview):

| Option | Choice |
|---|---|
| PCB | 2 layers, 1.6 mm, FR-4, qty 5 (the minimum), green, **LeadFree HASL** (JLC defaults to OSP) |
| Assembly | **Economic**, top side, qty 2–5 (fewer assembled boards = cheaper, the rest stay bare) |
| Tooling holes | Added by JLCPCB |
| Confirm parts placement | Yes, and check the preview: U3 antenna at the right edge, D1, U1/U2, VD2 polarity |
| Expected with this BOM | 32 BOM lines, 51 parts, **9** extended parts (r00tat's 8 plus R6 C4197) |
| Not assembled (on purpose) | X1 (eBUS, 2 holes 5.08 mm), J2 (I²C header), test pads |

Budget: the cart shows the real total. It's made up of the boards, a setup fee, $3 per extended part (9), the parts themselves (the ESP module is most of it), shipping and Danish VAT. JLC normally collects EU VAT at checkout for small orders.

To solder yourself afterwards: a 2-pole 5.08 mm screw terminal (KF301-2P / DG301-5.0-02P) for X1, or solder the bus wires straight in.

## License

Board design © r00tat, derived from the xyzroe eBus-TTL adapter, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The tuned BOM here is under the same licence. For personal use; don't sell boards.
