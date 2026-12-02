# Presence Sensors

Small USB-powered room sensors that tell Home Assistant whether someone is in the room and how bright it is, so lights can switch on and off by themselves. One sensor per room.

Unlike the PIR motion sensors (Hue and similar), the **24 GHz mmWave radar sees people who sit still**: reading, on the sofa, at a desk. So the light doesn't switch off under you after 2 minutes.

## Status

| Step | State |
|---|---|
| Idea and design | ✅ Done, Dec 2026 |
| Parts | 🟡 6× ESP32-C3 Super Mini, 6× BH1750 and LD2410C ordered. Buy more LD2410C (one per room). |
| First sensor on the desk (breadboard + ESPHome) | ⬜ |
| Tune the radar in one room (gates, timeout) | ⬜ |
| Light automation in HA | ⬜ |
| Printed case + mount | ⬜ |
| Roll out to more rooms | ⬜ |

## Per sensor

| Part | Why |
|---|---|
| ESP32-C3 Super Mini | Wi-Fi + ESPHome. No Zigbee, which isn't needed: it's mains powered and on Wi-Fi. |
| HLK-LD2410C 24 GHz radar | Presence (moving **and** still), distance. Reports over UART, plus a simple OUT pin. |
| BH1750 (GY-302) | Room brightness in lux, so the light only switches on when the room is actually dark. This replaces "after sunset" rules, which ignore clouds, which way the room faces and how dark it already is in winter afternoons. |
| USB-C charger 5 V ≥ 0.5 A + cable | Power. The radar draws about 80 mA, so this can't run on a battery for long. |
| Printed case (PETG or PLA), 4 jumper wires | The radar sees through 1–2 mm of plastic, but **not** through metal or metallic paint. |

About €7 per sensor plus a charger.

## Wiring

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

Pins to avoid on the C3 Super Mini: GPIO2, GPIO8 and GPIO9 are boot strapping pins (GPIO8 also drives the blue LED and GPIO9 is the BOOT button). Logs go over the native USB port, so GPIO20/21 are free for the radar.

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
| `enclosure/` | Case and mount (empty for now) |
