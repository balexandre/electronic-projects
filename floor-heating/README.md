# Floor Heating

The water floor heating in Home Assistant: each room's temperature, setpoint, heat/off and the wall thermostat's battery, with control from HA. The manifold is run by a **Wavin AHC 9000** controller (16 channels, no display fitted) with wireless room thermostats and the blue Wavin actuators on the return manifold.

The AHC 9000 has a built-in **Modbus RTU interface on RS-485**, on the two RJ45 sockets under the box (the same sockets the optional display would use). An ESP32-C3 with an RS-485 transceiver plugs into one of them, runs ESPHome with heinekmadsen's [`wavinahc9000v4`](https://github.com/heinekmadsen/esphome_components/tree/main/components/wavinahc9000v4) component, and the [Wavin Floor Heating](https://github.com/nic6911/ha-wavin-floor-heating) HACS integration turns each zone into an HA device. Local only: no cloud, no MQTT, and the wall thermostats keep working as before.

## Status

| Step | State |
|---|---|
| Identify the controller and how to reach it | ✅ Done, Dec 2026: AHC 9000, Modbus on RJ45 |
| Choose hardware: ready-made module or DIY | 🟡 Leaning to the module |
| Buy it + a short straight RJ45 patch cable | ⬜ |
| Flash `firmware/floor-heating.yaml` (the module ships with Nilan firmware) | ⬜ |
| Plug in, check zones appear in the topology sensor | ⬜ |
| Install the HACS integration, name the zones by room | ⬜ |
| HA: dashboard cards, maybe heat-pump-aware automations | ⬜ |

## Where things are

- [firmware/floor-heating.yaml](firmware/floor-heating.yaml): ESPHome config, works for the module and the DIY build
- [firmware/secrets.example.yaml](firmware/secrets.example.yaml): copy to `secrets.yaml`, add Wi-Fi and the API key
- [docs/notes.md](docs/notes.md): the port pinout, the protocol, the manifold's channels, sources

## Hardware

### Option A: ESP32 Modbus Module (recommended)

nic6911's [ESP32 Modbus Module](https://github.com/nic6911/ESP32_Modbus_Module) Rev2, sold by [uStepper](https://www.ustepper.com/shop/#!/products/esphome-modbus-module) for **€44 incl. VAT**. An ESP32-C3, RS-485 transceiver and a 5–24 V switch-mode buck converter in a printed case, with its RJ45 wired to the Wavin pinout.

- **Cable:** a straight RJ45 patch cable from the AHC 9000's socket to the module. Nothing to solder.
- **Power:** from the AHC 9000's 24 V on pins 7/8 through the same cable, or USB-C. **Not both at once.**
- It's the hardware the component and the integration are developed and tested on.
- It comes flashed for a Nilan ventilation unit: reflash it over USB-C with `firmware/floor-heating.yaml` before plugging it in.
- Shop note: an AHC 9000 with only **2 zones** has no Modbus. Ours is the 16-channel unit, so that doesn't apply.

### Option B: DIY (~€5)

Same pins as the module, so the same YAML:

| Part | Note |
|---|---|
| ESP32-C3 Super Mini | From the [presence-sensors](../presence-sensors/) batch, if one is spare |
| RS-485 transceiver, **3.3 V** (MAX3485 or MAX3072E breakout) | A 5 V MAX485 would need level shifting on RO |
| Buck converter **rated for 24 V in**, set to 5 V | Many cheap "3V3" modules die at 24 V. Or skip it and use USB |
| RJ45 breakout + patch cable, case | |

```
AHC 9000 RJ45                 transceiver          ESP32-C3 Super Mini
  pin 6  A  ──────────────── A
  pin 3  B  ──────────────── B
                               RO ──────────────── GPIO20 (RX)
                               DI ──────────────── GPIO21 (TX)
                               DE + /RE ────────── GPIO3
  pin 1,2  GND ───────────── GND ───────────────── GND
  pin 7,8  +24 V ── buck ── 5 V ────────────────── 5V    (or USB-C instead, not both)
                            3V3 ── VCC (transceiver)
```

Pins 4 and 5 are not used. The port is **not galvanically isolated**: never plug the AHC 9000's sockets into network equipment, and don't plug the ESP into a laptop over USB while it's powered from the 24 V.

The module is €39 more than DIY but needs no soldering, takes 24 V safely and arrives tested. That's why it's the recommendation.

## Setup

1. Copy `firmware/secrets.example.yaml` to `firmware/secrets.yaml` and fill it in.
2. Flash over USB-C, **not plugged into the AHC 9000** (see the isolation note above): `esphome run firmware/floor-heating.yaml`, or paste it into the HA ESPHome add-on.
3. Unplug USB, connect the patch cable to either RJ45 socket under the AHC 9000. The module powers up from the controller.
4. In the device's logs (ESPHome add-on → Logs, over Wi-Fi) or on the `Wavin zone topology` sensor, the zones appear within about a minute: one per thermostat, with its channels, like `Zone (1+2)`.
5. HACS → add custom repository `https://github.com/nic6911/ha-wavin-floor-heating` (Integration) → install → restart HA.
6. HA discovers the module. Configure it and paste the API key from `secrets.yaml` as the **Noise key**.
7. Rename each zone device to its room (channel map in [docs/notes.md](docs/notes.md)).

Each zone gets: a climate entity (heat/off, setpoint, current temperature), battery, child lock, and floor temperature/limits only if its thermostat has a floor probe. Setpoint changes at the wall show up in HA, and HA only writes when you change something.

## Things to know

- **One Modbus master only.** The display is a master too, so never fit the display while the module is connected. We have no display, so this is only a note for later.
- **Firmware:** Modbus needs AHC firmware MC61015 or newer. Without a display there's no way to see the version until the module is connected. If no zones show up, that's the first suspect.
- **EEPROM wear:** setpoints are stored in the AHC's EEPROM. Don't build automations that change setpoints every few minutes; the integration's external-sensor feature is limited to one write per hour for this reason.
- A channel without a paired thermostat can't be controlled from HA.
- Floor heating is slow (hours). Big setpoint swings from automations rarely help; small night setbacks or heat-pump-aware tweaks do.
