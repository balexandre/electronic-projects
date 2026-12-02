# Meter LED Reader

A battery-powered Zigbee sensor that sits on the pulse LED of the main electricity meter, so Home Assistant (ZHA) shows whole-house power in near real time plus a kWh total for the Energy dashboard.

The meter is an Echelon 83331-3IAAD, 3-phase, from 2009. It has no P1/HAN port, but it has a red **1000 imp/kWh** LED (1 flash = 1 Wh). The meter is sealed and belongs to the grid company, so the sensor only sticks onto the front.

📄 **Full design:** [led-reader.html](led-reader.html) has the circuit diagram, mounting drawing, parts list, firmware outline, Zigbee clusters, power budget and sources. GitHub shows HTML as source code, so open it [rendered via htmlpreview](https://htmlpreview.github.io/?https://github.com/balexandre/electronic-projects/blob/main/meter-led-reader/led-reader.html), or download it and open it in a browser.

## Status

| Step | State |
|---|---|
| Design (sensor, MCU, firmware route, power, parts) | ✅ Done, Dec 2026 |
| Check: socket in or near the meter cabinet? Metal cabinet? | ⬜ |
| Range test: SNZB-02D inside the closed cabinet, check RSSI/LQI in ZHA | ⬜ |
| Decide: DIY or frient EMI 2 LED (EMIZB-141) | ✅ **Buying the frient** (Amazon.de, 312 DKK, Dec 2026). ZHA supports it with a built-in quirk, and its default of 1000 imp/kWh matches the meter. The DIY steps below are only needed if the frient can't read this meter. |
| Buy parts | ⬜ See the parts list in the design |
| Breadboard the optical front-end, check pulse width and brightness | ⬜ |
| Firmware: Zigbee sleepy end device with the Metering cluster | ⬜ |
| Measure current and confirm the battery budget | ⬜ |
| Enclosure, foam ring and mounting on the meter | ⬜ |

## Decisions in short

| Question | Answer |
|---|---|
| Light sensor | **TEPT5600 phototransistor + MCP6541 nano-power comparator** with hysteresis, feeding an edge interrupt. About 1.3 µA idle; works for any pulse width above about 0.5 ms. |
| TSL2561? | Only as a **fallback** or for alignment tests. It must convert nonstop at about 0.24 mA, so 2× AA last about 1 year. |
| Pulse width | Not published for the Echelon (other 1000 imp/kWh meters state 40 ms). The design counts edges, so the width doesn't matter, and setup mode logs the real value. |
| MCU / firmware | **Seeed XIAO nRF52840** with **nRF Connect SDK + Zigbee R23 add-on (ZBOSS)**, as a sleepy end device with a custom C app. The runner-up is ESP32-H2 with esp-zigbee-sdk (3–5× shorter battery life). ESPHome Zigbee isn't ready for this yet (Analog Input only, nRF52 sleep-current issues). The ESP32-S3 has no Zigbee radio, so it only suits a USB-powered Wi-Fi build. |
| Home Assistant | Standard **Metering cluster 0x0702** (Wh summation, W demand, unit 0, divisor 1000) plus Power Configuration. **No ZHA quirk is needed**: ZHA creates a W power sensor and a kWh `total_increasing` energy sensor for the Energy dashboard. |
| Report rate | Power is checked every 15 s and sent when it changes; energy every 5 min. The firmware sets the rate, not ZHA. |
| Battery | **2× AA Energizer Ultimate Lithium (L91)**. About 19 µA average (estimated), so 10+ years on paper; plan on about 5. Fine in a cold cabinet. |
| Range | The Zigbee network has no routers yet. If the cabinet test is weak (below about −80 dBm), add a mains Zigbee plug near the cabinet. If the cabinet is metal, put the box outside it on a cable, with only the optical head on the meter. |
| Cost | About 390–490 DKK DIY, against about 575–820 DKK (€77–110) for the frient EMI 2 LED, which ZHA supports. |

## Safety

- The XIAO's BAT pads are wired to a Li-ion charger. Diode D1 stops USB from charging the lithium **primary** AA cells, but **switch SW1 off before plugging in USB** anyway.
- Attach the sensor to the meter with removable strips only, and keep the display, nameplate and seals visible.

## Where things are

| File | What's in it |
|---|---|
| [led-reader.html](led-reader.html) | The full design page |
| `firmware/` | Not started (will hold the nRF Connect SDK app) |
| `enclosure/` | Not started (will hold the box and optical-head CAD/STL) |
