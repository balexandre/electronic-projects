# eBUS Adapter (DIY)

A home-made eBUS stick for the Vaillant aroTHERM plus heat pump: a small opto-isolated board plus one of the ESP32-C6 dev boards, running ESPHome. Home Assistant gets flow/return and outdoor temperatures, energy used and heat produced (for COP), and later the setpoints, all locally without the Vaillant cloud.

It replaces the ready-made [ebusd adapter v5-c6](https://adapter.ebusd.eu/v5-c6/stick.en.html) (about €70 + shipping). Parts cost about €10, plus a C6 board already in stock.

This is **not a copy of the ebusd adapter**. That one is closed hardware and its terms forbid copying it. This build uses the open [xyzroe eBus-TTL adapter](https://github.com/xyzroe/eBus-TTL-adapter) circuit, with the "v2" changes from [r00tat/homeassistant-vaillant-ebus](https://github.com/r00tat/homeassistant-vaillant-ebus). See [License](#license).

## Status

| Step | State |
|---|---|
| Research and circuit | ✅ Done, Dec 2026 |
| Schematic ([docs/schematic.svg](docs/schematic.svg)) and ESPHome config | ✅ Done, not tested on hardware |
| Simulation ([sim/](sim/)): 31/31 checks pass with the tuned values | ✅ Done, Dec 2026 |
| PCB | ⬜ Deciding: own shield for the dev board, or r00tat's v2.2 board |
| Buy the parts (list below) | ⬜ |
| Check which controller is installed and where the eBUS terminals are | ⬜ |
| Build on perfboard, bench test without the bus (fail-safe check) | ⬜ |
| Listen-only on the bus, check the participant list in the log | ⬜ |
| Sensors in HA, energy dashboard / COP | ⬜ |
| Printed case | ⬜ |
| Allow writing (setpoints, hot water boost) | ⬜ maybe |

## Before building: is there a simpler way?

- If the house already has a **myVAILLANT internet gateway** (VR 920 / VR 921 / VR 940f, or the myVAILLANT app works), try the [mypyllant](https://github.com/signalkraft/mypyllant-component) integration in HA first. No hardware, but it goes through the cloud, updates slowly, and Vaillant can rate-limit or change it.
- The stick gives local data every few seconds, more values (flow, compressor, energy per use), and works when the internet is down.

## How it works

eBUS is a two-wire bus at 2400 baud. The bus idles at 15–24 V (logic 1). A device sends a 0 by pulling the bus down to about 9–12 V. The bus also powers small devices, and the wires can be connected either way round.

![schematic](docs/schematic.svg)

1. **Input and supply.** A bridge rectifier (D1) makes the polarity irrelevant. VD1 clamps spikes. R2, VD3 and Q2 make a steady ≈ 6.8 V (VCC_E) from the bus for the comparator.
2. **Reference.** A divider makes REF ≈ 3.5 V and QREF ≈ 1.7 V, both following VCC_E.
3. **Transmit.** The ESP drives optocoupler U1. When U1 is on, comparator Y1A turns Q1 on, which pulls the bus down to about 10 V through VD2 (a 0 bit).
4. **Receive.** Y1B compares the bus voltage with a ≈ 13 V threshold (with a little hysteresis) and drives optocoupler U2, which pulls the ESP's RX low on a 0 bit.

Only the two optocouplers cross between the bus side (left) and the ESP side (right). The ESP is powered by USB, never from the bus.

### The important part: fail-safe transmit

In the original xyzroe circuit, the bus is pulled low whenever the ESP is off, booting or unplugged. That blocks all communication between the heat pump and the controller. Here, comparator Y1A's inputs are swapped and TX is inverted in software, so:

- ESP off, booting, crashed or TX wire loose → U1 off → Q1 off → **bus free**.
- R23 (10 kΩ) holds the TX pin low while the ESP boots.

The cost is that the ESP's TX pin must be set `inverted: true` (it is, in the config). This "v2" variant is a paper design: r00tat built and tested v1, but v2 has not been tested on hardware by them either. So the bench test below matters.

## Parts (through-hole, for perfboard)

| Ref | Part | Qty | Notes |
|---|---|---|---|
| D1 | Bridge rectifier DB107 or W04M (1 A) | 1 | Any small 100 V+ bridge |
| VD1 | Zener 27 V, 1 W (1N4750A) | 1 | Overvoltage clamp |
| VD2 | Zener 8.2 V, 1 W (1N4738A) | 1 | Sets the "0" level. Must be 1 W. |
| VD3 | Zener 7.5 V, 0.5 W, 2 % (BZX79-B7V5) | 1 | Supply reference. A 5 % one (BZX55C7V5) works too |
| Q1, Q2 | BC337 (NPN) | 2 | |
| Y1 | LM393N (DIP-8) + socket | 1 | |
| U1, U2 | PC817C optocoupler (DIP-4) | 2 | "C" = CTR 200–400 % |
| R1 | 2.2 kΩ | 1 | All resistors ¼ W, 1 % metal film. R1, R6 and R12 differ from r00tat's v2, see [Simulation](#simulation) |
| R2 | 4.7 kΩ | 1 | |
| R3, R5 | 51 kΩ | 2 | |
| R4 | 2.2 kΩ | 1 | |
| R6 | 240 kΩ | 1 | |
| R7, R8 | 100 kΩ | 2 | |
| R9 | 2 MΩ | 1 | Hysteresis |
| R10 | 1.5 kΩ | 1 | |
| R11, R23 | 10 kΩ | 2 | |
| R12 | 560 Ω | 1 | |
| R13, R14 | 1 kΩ | 2 | |
| C1 | 470 nF film/ceramic | 1 | |
| C2, C9 | 100 nF ceramic | 2 | C9 close to Y1 pins 8 and 4 |
| LEDs | 3 mm red (TX), 3 mm yellow (RX) | 2 | |
| X1 | 2-pin screw terminal, 5.08 mm | 1 | Bus wires |
| | Perfboard ~50 × 70 mm, 4 wires or female headers | 1 | |
| | ESP32-C6 dev board (Waveshare ESP32-C6-DEV-KIT-N8) | 1 | From stock ([parts.md](../parts.md)) |
| | USB-C cable + 5 V USB charger | 1 | Powers the ESP side |
| | 2-wire cable to the bus, 0.5–0.75 mm² | ~2 m | Bell wire or LiYY is fine |

All from Reichelt, Conrad, AliExpress, or a Danish shop like Let Elektronik. Resistor and zener assortments are cheaper if more projects need them.

## Wiring to the C6 board

```
Front-end (ESP side)        Waveshare ESP32-C6-DEV-KIT-N8
  TX (to R12 / R13 / R23) ◄── GPIO2   (UART TX, inverted in ESPHome)
  RX (U2 collector, R11) ───► GPIO3   (UART RX)
  3V3 (R11, R14) ──────────── 3V3
  GND (U1/U2 emitter side) ── GND
```

GPIO2 and GPIO3 are not boot strapping pins on the C6. Avoid GPIO8 (RGB LED), GPIO9 (BOOT) and GPIO15, and leave GPIO12/13 alone (native USB). Logs come over the board's native USB-C port.

## Simulation

The circuit was simulated in ngspice before building anything ([sim/](sim/), 31 checks). It models the bus supply with a current limit, other devices sending, the ESP pin, and optocouplers from weak to strong and slow. Results with the values in this README:

| Check | Result |
|---|---|
| Bus free with the ESP off or booting (fail-safe) | ✅ bus untouched at 15, 20 and 24 V |
| VCC_E over a 15–24 V bus | 6.76–6.81 V (target 6.65–7.05) |
| Sending a 0 | bus at 9.8–9.9 V (target 9–12) |
| 0 bit stretched by optocoupler turn-off | +14 µs typical, +61 µs with a slow optocoupler (a bit is 417 µs) |
| RX threshold incl. 2 % zener / 1 % resistors | 12.2–13.8 V, 0.6 V hysteresis (between the 0 band ≤ 12 V and the 1 band ≥ 15 V) |
| RX delay on the rising edge | +19 µs typical, +82 µs slow optocoupler |
| VD2 if TX ever gets stuck on | 0.4 W (50 mA supply), 0.8 W (100 mA), within its 1 W |
| Idle current from the bus | about 6 mA (mostly R4 and VD3), the same as the original xyzroe adapter |

Three values were changed from r00tat's v2 because of it:

- **R6 220k → 240k.** With 220k the RX threshold can drop to 11.5 V with normal part tolerances, which is inside the 0 band, so a weak 0 from another device could be missed. 240k centres it at about 13 V.
- **R1 4.7k → 2.2k and R12 270 → 560 Ω.** U1 was driven much harder than needed, so it switched off late and stretched every sent 0 by about 28 µs (117 µs with a slow part). Now 14 µs (61 µs). The weakest case (CTR 70 %) still switches with about 3× margin, and the current from the ESP pin drops from about 10 to 5.5 mA.

![simulated waveforms](docs/waveforms.svg)

## Build notes

- Keep **≥ 3 mm** of bare board between the bus side and the ESP side. Cut the perfboard strips (or don't bridge them) under the optocouplers.
- If building from r00tat's v1 perfboard layout, these are the changes: swap the wires to Y1 pins 2 and 3; R1 20k → 2.2k; R2 1k → 4.7k; R6 360k → 240k; R12 → 560 Ω; R9 1.5M → 2M; R10 2.2k → 1.5k; VD1 24 V → 27 V; VD2 7.5 V → 8.2 V 1 W; VD3 7.5 V 2 %; add R23 (10k TX to GND) and C9; R13/R14 1k. The schematic above already has all of these.
- Use a socket for the LM393 so it can be swapped.

## Bring-up

**Bench, no bus connected:**

1. Flash the ESPHome config over USB, with `listen_only: true` (the default here).
2. **Fail-safe check:** measure the TX pin. It must be **0 V**, and the red TX LED off: while running, while holding the RESET button, and with USB unplugged. If the TX LED is on or the pin is high while idle, stop and check the `inverted: true` setting and R23.
3. Optional, with a 24 V bench supply through a 1 kΩ resistor on X1 (any polarity): VCC_E (Y1 pin 8 to pin 4) should read 6.65–7.05 V, REF (Y1 pin 6) ≈ 3.5 V, and the bus terminals stay near 24 V while the ESP is off or rebooting.

**On the bus:**

4. **Switch off the heat pump and controller at the fuse first.** The eBUS itself is low voltage, but the terminal boxes it lives in often also carry 230 V.
5. Connect X1 to the BUS terminals of the controller (the wall base of a sensoCOMFORT VRC 720, or the BUS terminals in the indoor unit). Either way round is fine. If unsure where they are, ask the installer: this is a 5-minute job for them.
6. Power the ESP by USB, then switch the heat pump back on.
7. With a multimeter on the bus: about 15–24 V with small dips. If it sits around 10 V all the time, the adapter is holding the bus: disconnect it.
8. In the ESPHome log, watch for bus participants. Values should appear in HA within a minute or two.
9. Only once reading has run stable for some days: choose a free initiator address (0x31 is usually free) and consider `listen_only: false`.

Don't power the ESP from the bus terminals or a power supply connected to them. Use a separate USB charger.

## Firmware

[firmware/ebus.yaml](firmware/ebus.yaml) uses [CommunityFirmware/esphome-ebus](https://github.com/CommunityFirmware/esphome-ebus) (needs ESPHome 2026.10 or newer). The ESP decodes the bus itself, so there is no ebusd to run. It is set up for a **sensoCOMFORT VRC 720** controller (bus address 0x15) and was tested by its author on that controller. With another controller (VRC 700, multiMATIC) the sensor list will need changes.

Secrets go in `secrets.yaml` (git-ignored). [firmware/secrets.example.yaml](firmware/secrets.example.yaml) lists the keys.

**Alternative: ebusd.** If more values or writing are needed later, the ESP can instead act as a plain serial-to-TCP bridge (the [esphome-stream-server](https://github.com/oxan/esphome-stream-server) component on port 9999), and the ebusd app in HA does the decoding with the Vaillant config files. Reading works well that way; writing is less reliable through a plain bridge than with the official adapter.

## Enclosure

To print later, in `enclosure/`. Things to keep in mind:

- PETG or ASA if it sits near the warm indoor unit, PLA is fine elsewhere.
- A slot for the USB-C cable, two holes or a gland for the bus wires, and a window or light pipes for the TX/RX LEDs.
- An inner wall between the bus side and the ESP side, and a few vent slots.
- M2 heat-set inserts (in stock) for the lid, and magnets or screw tabs for mounting.

## License

The circuit is derived from the [xyzroe eBus-TTL adapter](https://github.com/xyzroe/eBus-TTL-adapter) (© xyzroe) with changes from [r00tat/homeassistant-vaillant-ebus](https://github.com/r00tat/homeassistant-vaillant-ebus). Both are licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), and so are the schematic and hardware notes in this folder: personal, non-commercial use, same license for derivatives. Building one for your own heat pump is fine; selling them is not.

Use at your own risk. A faulty adapter can disturb the communication between the heat pump and its controller.
