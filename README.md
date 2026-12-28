# Electronics projects

All of my DIY electronics projects, one folder each. Most of them are about electricity in a Danish home: showing the hourly price and measuring what the house and the heat pump use.

| Project | What it is | Hardware | Status |
|---|---|---|---|
| [kitchen-display](kitchen-display/) | Round kitchen display with the electricity price now, the coming hours, tomorrow and the wind forecast | Waveshare ESP32-S3-Touch-LCD-2.1, Li-pol battery | Planning, parts partly bought |
| [kitchen-ipad-holder](kitchen-ipad-holder/) | 3D-printed landscape holder for the kitchen iPad on the side of a cabinet: slide in from the left onto a fixed Lightning plug, cable hidden, hangs on a hidden screwed plate | iPad Air (A1474), Apple Lightning cable, PETG print | v2 designed (hidden mount, no speaker windows); plug clip reprint and mount test to print |
| [meter-led-reader](meter-led-reader/) | Battery Zigbee sensor on the main meter's 1000 imp/kWh LED, giving live W and kWh in Home Assistant (ZHA) | frient EMI 2 LED; DIY design on XIAO nRF52840 kept as fallback | Bought the [frient](https://www.amazon.de/dp/B0CGVB6LGC) |
| [presence-sensors](presence-sensors/) | Room presence (mmWave, sees people sitting still) and light level, to switch lights from Home Assistant | ESP32-C3 Super Mini, LD2410C, BH1750, ESPHome, printed case | Design + ESPHome config + case done, parts ordered |
| [ebus-adapter](ebus-adapter/) | eBUS stick for the Vaillant aroTHERM plus heat pump: temperatures, energy and COP in Home Assistant, locally | Ready-made eBUS Adapter Stick C6 (ESP32-C6), ESPHome; DIY board kept as an alternative | Ordered, on backorder; guide and config ready |
| [garage-door](garage-door/) | Open, close and see the garage door in Home Assistant: a relay presses the opener's wall-button input, a Zigbee sensor reports open/closed | Shelly Plus 1, Aqara door sensor (ZHA), Valport/SEIP TS 100 opener | Working: open/close from HA, open/closed state, left-open alert |
| [water-meter-reader](water-meter-reader/) | Water use in Home Assistant from the water meter's own wireless M-Bus radio (Axioma Qalcosonic W1), total m³ for the Energy dashboard and a leak alert | ESP32-C3 Super Mini, CC1101 868 MHz, ESPHome | Planning: ESPHome config done, utility does not give the AES key |
| [floor-heating](floor-heating/) | The water floor heating's rooms in Home Assistant (temperature, setpoint, heat/off, thermostat battery) through the Wavin AHC 9000 controller's RS-485 Modbus port | nic6911 ESP32 Modbus Module (ESP32-C3 + RS-485), or DIY C3 + MAX3485; ESPHome `wavinahc9000v4` + HACS integration | Bought [ESPHome WiFi Modbus Module for Home Assistant](https://www.ustepper.com/shop/#!/products/esphome-modbus-module/) and have wavin [code running](https://github.com/nic6911/ESP32_Modbus_Module) |
| [electrical-board](electrical-board/) | Modernise the 3-phase main board: breakers (RCBOs) instead of screw fuses, 30 mA type A on every circuit, main switch, surge protection. Electrical, not electronics; installed by an autoriseret elinstallatør | RCBOs, SPD, main switch | Planning: draft parts list, mapping circuits next |
| [electricity-supplier](electricity-supplier/) | Which hourly-price electricity supplier is cheapest for our usage: a year of meter data split into spot, grid & taxes and the supplier's share | None (Home Assistant data) | Compared, decided for [OK El Højt Forbrug](https://www.ok.dk/privat/produkter/el/bestil-ok-el/ok-el-hoejt-forbrug) |
| [cameras](cameras/) | Outside cameras from battery to wired, so they record all the time: placement drawn from the house model | [UniFi Protect NVR Instant](https://eu.store.ui.com/eu/en/category/physical-security-nvr/collections/unvr-instant/products/unvr-instant-kit)/ [Eufy NVR System S4 Max](https://www.ankernordics.com/products/e8e00121) | Planning: placement done, deciding on the kit |
| [attic-sensor](attic-sensor/) | Year-round attic temperature and humidity, to see if network gear can live up there; also a Zigbee router towards the garden and garage. Printed holder on a roof truss that holds the sensor by its left side on pegs in its own holes, vented back left open | IKEA VINDSTYRKA (ZHA), PETG print | Holder designed, to print and test fit |

## Learn

[learn/](learn/) is a small web page to look things up: which ESP32 to use when, 24 sensors with wiring and ESPHome config, a tool that checks which sensors fit together, pinouts and size drawings, case parts, and ideas for the house, garage and garden. Open `learn/index.html` in a browser; it needs no build step.

## Layout

Each project folder follows the same pattern:

```
<project>/
  README.md     what it is, a status table, and where things are
  CLAUDE.md     short context for an AI assistant (optional)
  docs/         design notes, shopping list, options, roadmap
  firmware/     source code
  enclosure/    CAD and STL files
```

To add a project, create a folder with a `README.md`, then add a row to the table above.

Shared stock (boards, sensors, connectors) and what each part is for is listed in [parts.md](parts.md). Board and part sizes for case design (ESP32-C3 Super Mini, CC1101, USB-C socket, radar, magnets) are in [boards.md](boards.md), with the parameter names the CAD files use.

## Related

- [hourly-electricity-price](https://github.com/balexandre/hourly-electricity-price) publishes the price and wind data that the kitchen display reads.

## Rules

- Never commit Wi-Fi passwords, tokens or keys. They go in `secrets.h`, `secrets.yaml` (ESPHome) or `.env`, which `.gitignore` covers in every folder.
- This repository is public, so leave out home details (IP addresses, names, exact location).
