# Presence Sensors

Small USB-powered room sensors that tell Home Assistant whether someone is in the room and how bright it is, so lights can switch on and off by themselves. One sensor per room.

Unlike the PIR motion sensors (Hue and similar), the **24 GHz mmWave radar sees people who sit still**: reading, on the sofa, at a desk. So the light doesn't switch off under you after 2 minutes.

## Status

| Step | State |
|---|---|
| Idea and design | ✅ Done, Dec 2026 |
| Parts | ✅ On hand for the first sensors: ESP32-C3 Super Mini, BH1750 and LD2410C. Buy more LD2410C (one per room). |
| First sensor on the desk (breadboard + ESPHome) | ✅ Radar and light sensor reading in HA, Dec 2026 |
| Tune the radar in one room (gates, timeout) | ⬜ |
| Light automation in HA | ⬜ |
| Printed case + mount | 🟡 Designed (v1.1), to print and test fit |
| Roll out to more rooms | ⬜ |

## Per sensor

| Part | Why |
|---|---|
| ESP32-C3 Super Mini | Wi-Fi + ESPHome. No Zigbee, which isn't needed: it's mains powered and on Wi-Fi. |
| HLK-LD2410C 24 GHz radar | Presence (moving **and** still), distance. Reports over UART, plus a simple OUT pin. |
| BH1750 (GY-302) | Room brightness in lux, so the light only switches on when the room is actually dark. This replaces "after sunset" rules, which ignore clouds, which way the room faces and how dark it already is in winter afternoons. |
| USB-C charger 5 V ≥ 0.5 A + cable | Power. The radar draws about 80 mA, so this can't run on a battery for long. |
| Printed case (PETG or PLA), hookup wire, USB-C panel socket (2-wire), 4× N52 8×3 mm magnets | The radar sees through 1–2 mm of plastic, but **not** through metal or metallic paint. See [Case](#case). |

About €7 per sensor plus a charger.

## Wiring

![Both sensors on one ESP32-C3, sharing the G pin](docs/wiring.svg)

The same wires, one sensor at a time:

![Step 1: the five radar wires](docs/wiring-radar.svg)

![Step 2: the four light sensor wires](docs/wiring-light.svg)

Do it with the USB cable unplugged, and tick off one wire at a time:

| Wire | ESP pin | goes to | What it does |
|---|---|---|---|
| 1 red | `5V` | radar `VCC` | Radar power. Needs 5 V, not 3.3 |
| 2 black | `G` | radar `GND` | Ground |
| 3 yellow | `3` | radar `OUT` | High = someone is there. A backup signal: the sensor works without it |
| 4 blue | `21` | radar `RX` | ESP talks to the radar |
| 5 green | `20` | radar `TX` | Radar talks to the ESP. `TX` always goes to the other side's receiving pin |
| 6 orange | `3.3` | BH1750 `VCC` | Light sensor power. 3.3 V, **not** 5V |
| 7 black | `G` | BH1750 `GND` | Ground, the same ESP pin as wire 2 |
| 8 teal | `7` | BH1750 `SCL` | I²C clock |
| 9 purple | `6` | BH1750 `SDA` | I²C data |

BH1750 `ADDR` stays empty (address 0x23). ESP pin `3` means GPIO3 and is not the `3.3` power pin. If you look at the ESP from underneath to solder, its left and right pin rows swap.

The same wiring as text:

```
ESP32-C3 Super Mini          LD2410C (5-pin, 2.54 mm)
  5V   ───────────────────── VCC   (needs 5 V, from USB)
  GND  ───────────────────── GND
  GPIO20 (RX) ◄───────────── TX
  GPIO21 (TX) ─────────────► RX
  GPIO3  ◄────────────────── OUT   (high = presence)

ESP32-C3 Super Mini          BH1750 (GY-302)
  3V3  ───────────────────── VCC
  GND  ───────────────────── GND
  GPIO6 ──────────────────── SDA
  GPIO7 ──────────────────── SCL
                             ADDR not connected (address 0x23)
```

The pictures come from `docs/gen_wiring.py`: change the pins there, in the text above and in the firmware together.

Pins to avoid on the C3 Super Mini: GPIO2, GPIO8 and GPIO9 are boot strapping pins (GPIO8 also drives the blue LED and GPIO9 is the BOOT button). Logs go over the native USB port, so GPIO20/21 are free for the radar.

## Case

![Front, on the corner wedge](docs/preview-front.png) ![Inside, seen from the back with the lid off](docs/preview-inside.png) ![Lid, inside](docs/preview-lid-inside.png)

A 44 × 44 × 17 mm box. The source is [enclosure/presence-sensor-case.solidcraft](enclosure/presence-sensor-case.solidcraft) (parametric, SolidCraft); the STEP file is for other CAD tools.

| File | Print | What it is |
|---|---|---|
| `usb-fit-test.stl` | flat, **print first** | The USB-C socket cutout in 3 sizes (12.0×6.0, 12.4×6.4, 12.8×6.8 mm; the cut corner marks the small end) |
| `case.stl` | front face down, no supports | The box. The radar sits in a pocket behind 1.0 mm of plastic |
| `case-lux.stl` | front face down, no supports | The same with a 3 mm window for the BH1750. Only one sensor needs it |
| `lid.stl` | flat face down | Snaps in. Keyhole for a screw or the stud, 2 magnet pockets |
| `wall-plate.stl` | flat | Flat wall: 2 countersunk screws (3–3.5 mm) or tape. Stud + 2 magnets |
| `corner-wedge.stl` | standing on its open end | Room corner, faces the room at 45°: tape on both walls. Stud + 2 magnets |

Layout, seen from the front: radar top left, ESP top right (USB-C down, its chip antenna at the top, clear of everything), USB-C panel socket in the bottom face under the ESP, and the BH1750 bottom left in a closed compartment so the ESP's LEDs don't light it.

Assembly:

1. Print the fit test and push a socket into each hole. Use the size that clicks in without wobbling; if it isn't the middle one, change `usb_w`/`usb_d` in the CAD file and re-export the case.
2. Flash ESPHome over the board's own USB-C before it goes into the case; later updates go over Wi-Fi. Don't power it from both USB-C ports at once.
3. ESP: no header pins, solder the wires to the pads. It lies flat side to the front (components towards the lid) in its pocket.
4. Radar: the plain antenna side (no components) against the front wall, the header (it runs along the long side) next to the ESP, with its pins pointing at the lid. Solder the wires low on the pins: there is no room for Dupont plugs. A dab of hot glue on two corners holds each board.
5. USB-C socket: clip it in from outside, shorten the wires to about 5 cm, red to `5V`, black to `GND`. The radar's VCC and GND go to the same pads.
6. BH1750 (lux version): no header pins either. Components facing the front, resting on the two ribs, the end with the two holes against the centre divider and the wire end against the stop on the outer wall. That puts the chip behind the window. Keep the solder flat on the component side, it sits close to a rib. The wires leave through the notch in the divider. The chip position is scaled from the seller's drawing (±0.5 mm): measure yours, and if it isn't 7.1 mm from the hole end, change `lux_chip_y` in the CAD and re-export.
7. Magnets: glue them (CA) into the lid pockets and the plate or wedge pockets. Check the polarity first, so lid and plate attract.
8. Snap the lid in. The notch in the bottom edge is for a small screwdriver to open it.

The case hangs on the stud (keyhole in the lid, slide down 8 mm) and the magnets pull the bottom flat to the plate, so it lifts off for tuning or flashing. It also hangs on a bare screw by the keyhole.

Print it in opaque PETG or PLA. No metal-, carbon- or glitter-filled filament in front of the radar. The magnets sit behind the radar and about 30 mm from the ESP's antenna, so they don't disturb either.

## Firmware (ESPHome)

- [firmware/presence-sensor.yaml](firmware/presence-sensor.yaml) is the shared config.
- [firmware/presence-example-room.yaml](firmware/presence-example-room.yaml) is one file per room: copy it, change the two names, flash.
- WiFi and API keys come from `secrets.yaml`, which git ignores. [firmware/secrets.example.yaml](firmware/secrets.example.yaml) shows the keys it needs.

Flash the first time over USB with the ESPHome Device Builder app in HA (or `esphome run presence-<room>.yaml`), then over Wi-Fi. HA finds it automatically through the ESPHome integration.

What shows up in HA per room: Presence, Moving target, Still target, Radar OUT pin, Illuminance, detection distances, Wi-Fi signal, and controls for the radar's timeout and maximum range. There is also a switch for the radar's own **Bluetooth**: turn it **off**, since it's on by default with a well-known password.

## Light automation

Start from HA's built-in **"Motion-activated Light"** blueprint, with the room's Presence sensor as the trigger. Or write it out:

```yaml
alias: Living room light by presence
mode: restart
triggers:
  - trigger: state
    entity_id: binary_sensor.presence_living_room_presence
    to: "on"
    id: "on"
  - trigger: state
    entity_id: binary_sensor.presence_living_room_presence
    to: "off"
    for: { minutes: 2 }
    id: "off"
actions:
  - choose:
      - conditions:
          - condition: trigger
            id: "on"
          - condition: numeric_state
            entity_id: sensor.presence_living_room_illuminance
            below: 30          # lux; tune per room
        sequence:
          - action: light.turn_on
            target: { area_id: living_room }
      - conditions:
          - condition: trigger
            id: "off"
        sequence:
          - action: light.turn_off
            target: { area_id: living_room }
```

Read the illuminance with the light still **off**, otherwise the light it switched on keeps the room "bright". The automation above only checks lux when it switches on, which avoids that.

## Tuning tips

- Mount it 1.5–2 m high, pointing into the room, not at a window, a fan, curtains or the heat pump. Moving air and vibrating objects can look like a person.
- Shorten the maximum distance gate (0.75 m per gate) so it doesn't see through a thin wall into the next room.
- Turn on "Engineering mode" for a while: it shows the energy per gate, so you can see what it picks up.
- Wi-Fi: many C3 Super Mini batches have a weak antenna. The config already sets `output_power: 8.5dB`, which is the usual fix.

## Where things are

| Path | What's in it |
|---|---|
| `firmware/` | ESPHome configs |
| `enclosure/` | Case, lid, wall plate, corner wedge, USB-C fit test: CAD, STEP and STL |
| `docs/` | Wiring pictures (and the script that draws them), case previews |

Case v1.1 moved the light window over the BH1750's chip and added a stop that holds that board in place. Don't print `case-lux.stl` from v1: its window is about 3 mm off.
