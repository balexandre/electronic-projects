# Parts on hand

Shared stock for all projects: what's bought, what it's for, and what to check when it arrives. Each project's own shopping list says what that project still needs.

## Ordered December 2026 (Amazon.de)

| Item | Qty | For | Notes |
|---|---|---|---|
| frient Electricity Meter Interface 2 LED (EMIZB-141) | 1 | [meter-led-reader](meter-led-reader/) | Replaces the DIY build. Put 2× lithium AA (Energizer L91) in it, not alkaline. |
| Waveshare ESP32-C6 dev board (ESP32-C6-WROOM-1-N8), 2-pack | as ordered | spare / Zigbee experiments; [ebus-adapter](ebus-adapter/) only for the [DIY alternative](ebus-adapter/diy-board.md) | Has Wi-Fi 6 and a Zigbee/Thread radio, and a PCB antenna. A USB-powered C6 can act as a Zigbee router, but ESPHome warns against that with Wi-Fi on, and reports the H2 as more reliable for Zigbee. |
| ESP32-C3 Super Mini | 6 | [presence-sensors](presence-sensors/) (one per room), 1 for [water-meter-reader](water-meter-reader/) | Wi-Fi/BLE only, no Zigbee. Many batches have a weak antenna: set `output_power: 8.5dB` in ESPHome if Wi-Fi drops. |
| MX1.25 2-pin plug + socket, 150 mm wires | 20 sets | [kitchen-display](kitchen-display/) battery, spares | Solder by the `+` on the board, not by wire colour. |
| LiPo 103450 "3000 mAh", PCM, 1.25 mm plug | 2 | kitchen-display (alternative cells) | Probably about 2000 mAh in practice. Check the plug polarity before connecting. |
| USB-C female, 2-pin, 3 A, snap-groove | 12 | kitchen-display dock, [presence-sensors](presence-sensors/) case | Check that a C-to-C charger gives 5 V (CC resistors present). |
| N52 magnets 8 × 3 mm | 80 | kitchen-display case and mounts, presence-sensors case (4 per sensor) | — |
| ruthex M2 heat-set inserts RX-M2x4 | 70 | all printed cases | Needs M2 screws (not on the order). |
| BH1750 (GY-302) light sensor | 6 | presence-sensors (one per room), kitchen-display | I2C, 0x23 or 0x5C. Kitchen display and presence sensors share the 6, so buy more if both need them. |
| LD2410C 24 GHz presence sensor | as ordered | presence-sensors (one per room), kitchen-display (on the dock) | Needs 5 V and draws about 80 mA, so mains/USB only. **Buy more:** one per room. |
| AS5600 magnetic encoder board | as ordered | spare: knob, wind vane, gate angle (see [learn](learn/)) | I2C, fixed address 0x36, so one per board. Needs a diametric magnet. |

## On backorder

| Item | Qty | For | Notes |
|---|---|---|---|
| eBUS Adapter Stick C6 with case (PIA24032P), Opencircuit | 1 | [ebus-adapter](ebus-adapter/) | Ordered 28 Dec 2026. The plug for the eBUS wires is included. |

## Already had

| Item | Qty | For |
|---|---|---|
| Waveshare ESP32-S3-Touch-LCD-2.1 | 2 | kitchen-display (+1 spare) |
| Li-pol 103450 2000 mAh (ledproff.dk 32947-0) | 2 | kitchen-display |
| TSL2561 light sensor | 1 | spare |
| Shelly Plus 1 | 1 | [garage-door](garage-door/) (dry-contact relay) |
| Shelly 1PM | 1 | spare (output is mains-fed, so not for the garage door) |
| Aqara door/window sensor MCCGQ11LM | 1 | [garage-door](garage-door/) |

## Still to buy

| Item | For | Notes |
|---|---|---|
| 2× Wago 221-413, thin 2-core cable (2 × 0.5 mm²), ~20 cm single-core wire | [ebus-adapter](ebus-adapter/) | To connect the eBUS Stick at the controller. Plus a USB-C charger and a USB-C data cable. |
| M2 screws | all printed cases | For the ruthex inserts. |
| CC1101 module with SMA socket (2-pack, 433 MHz-tuned is fine) + 868 MHz SMA antenna | [water-meter-reader](water-meter-reader/) | Frequency is set in software, no jumper. The board's 433 MHz tuning costs range at 868 MHz, which doesn't matter 1–2 m from the meter; the antenna matters more. 3.3 V only. |
