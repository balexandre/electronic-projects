# Water Meter Reader

Water use in Home Assistant, read from the meter's own radio. The water meter is an **Axioma Qalcosonic W1**, an ultrasonic meter with no moving parts, so pulse sensors (magnet, reflective dial) can't read it. But it already sends its reading every few seconds over **wireless M-Bus (868 MHz)**, which is how the utility reads it remotely. A **CC1101 radio on an ESP32-C3 Super Mini** with ESPHome picks up those telegrams, decrypts them with the meter's AES key and sends the total in m³ to Home Assistant.

Nothing touches the meter or the pipes, and the number is the one the utility bills.

## Status

| Step | State |
|---|---|
| Idea and approach | ✅ Done, Dec 2026 |
| Ask the water utility for the meter's AES key | ⬜ |
| Buy a CC1101 **868 MHz** module | ⬜ |
| Breadboard: flash, check that frames arrive near the meter | ⬜ |
| Key in `secrets.yaml`, total m³ in HA | ⬜ |
| HA: Energy dashboard → Water, leak alert (flow that never stops) | ⬜ |
| Case + mount next to the meter | 🟡 Designed (v1), to print and test fit once the CC1101 arrives |

## Where things are

- [firmware/water-meter.yaml](firmware/water-meter.yaml): ESPHome config (CC1101 + `q400` driver)
- [firmware/secrets.example.yaml](firmware/secrets.example.yaml): copy to `secrets.yaml`, add Wi-Fi, the meter ID and the key
- [enclosure/](enclosure/): the case, see [Case](#case)

## Parts

| Part | Why |
|---|---|
| ESP32-C3 Super Mini | Wi-Fi + ESPHome. One from the [presence-sensors](../presence-sensors/) batch. |
| CC1101 module with SMA socket + an **868 MHz** SMA antenna | The wM-Bus receiver. The frequency is set in software (no jumper), but most boards sold are tuned for 433 MHz: their few matching parts and the antenna lose signal at 868 MHz. Next to the meter that's fine: upstream's tested board (Ebyte E07-M1101D-SMA) is a 433 MHz board too. Swap its antenna for an 868 MHz one. |
| USB-C charger 5 V + cable | Power. Mains, as the radio listens all the time. |

About €10 plus a charger.

## Wiring

```
ESP32-C3 Super Mini          CC1101 (868 MHz)
  3V3  ───────────────────── VCC   (3.3 V only, not 5 V)
  GND  ───────────────────── GND
  GPIO3 ◄─────────────────── GDO0  (interrupt)
  GPIO4 ──────────────────── CSN
  GPIO5 ──────────────────── SCK
  GPIO6 ──────────────────── MOSI (SI)
  GPIO7 ◄─────────────────── MISO (SO / GDO1)
                             GDO2 not connected
```

These are the pins of upstream's tested C3 Super Mini example. GPIO2, 8 and 9 stay free (strapping pins, LED, BOOT button); logs go over the native USB port.

Place it within a metre or two of the meter, antenna upright and not flat against pipes or metal shelves.

## Case

![Open, from the USB-C end](docs/preview-open-top.png) ![Open, from the antenna end](docs/preview-open-bottom.png) ![Closed](docs/preview-closed.png)

A 22 × 65 × 16 mm box (39 mm wide with the screw ears) that hangs on the wall next to the meter: antenna socket out the top, so the whip stands upright, and USB-C out the bottom. The source is [enclosure/water-meter-case.solidcraft](enclosure/water-meter-case.solidcraft) (parametric, SolidCraft); the STEP file is for other CAD tools. Board sizes come from [boards.md](../boards.md).

| File | Print | What it is |
|---|---|---|
| `case.stl` | back face down, no supports | The box. ESP at the bottom, CC1101 on two rails above it |
| `lid.stl` | **top face down** (flip it in the slicer) | Slides in from the bottom end and clicks shut |

Inside, from the bottom:

- **ESP32-C3** lies flat on the floor, components up, its own USB-C port in the hole in the bottom wall (a 12.4 × 6.4 mm recess outside takes the cable's plug). A rib stops it sliding back.
- **Wires**: 7 short wires in the 4 mm gap between the boards.
- **CC1101** sits on two side rails, 7 mm above the floor, components up, with room below for its header pins. Solder the wires to the pins close to the board and cut the pins short. The SMA socket drops into the U-slot in the top wall, and the lid holds it down.

The lid slides in grooves from the USB end. A flexible tongue with a small catch clicks behind the bottom wall; lift the tongue with a fingernail to slide it out. No magnets or screws needed.

Mounting: 2 countersunk ears for 3–3.5 mm screws, or double-sided foam tape on the flat back.

**PLA or PETG:** either works, as it's indoors at room temperature. PETG is the better pick: it copes with a damp cupboard and cold-pipe condensation, and the lid's tongue flexes without cracking. Use a plain colour, not metal- or carbon-filled filament (it's in front of the radio).

**Before printing:** the CC1101 sizes are from the seller's photos. When it arrives, measure the board length and width, the PCB thickness, and how far the SMA thread starts from the board edge (`cc_l`, `cc_w`, `cc_t`, `sma_base`). Change them in [boards.md](../boards.md) and in the CAD file, then re-export.

## The AES key

The meter encrypts its telegrams. Email the water utility and ask for the **AES key (krypteringsnøgle) for the wireless M-Bus telegrams of meter serial number …**, saying it's for reading your own consumption in a home system. Danish utilities usually send it within a few days. It's 32 hex characters and goes only in `secrets.yaml`.

The meter ID in `secrets.yaml` is the serial number on the meter (`SN:`), all 8 digits with leading zeros, as `"0x…"`: the wM-Bus ID is the serial number read as hex digits.

## Setup

1. Copy `firmware/secrets.example.yaml` to `firmware/secrets.yaml` and fill it in.
2. Flash over the board's USB-C: `esphome run firmware/water-meter.yaml`.
3. Watch the log next to the meter. `Frame received: RSSI=…` lines mean the radio works. A frame every few seconds with a good RSSI (better than about −90 dBm) is fine.
4. Once the key is in, `Water total` shows the same m³ as the meter's display (3 decimals).
5. In HA: **Settings → Dashboards → Energy → Water consumption**, add `sensor.water_meter_water_total`.

If frames arrive but no value: check the meter ID, the key, and that the frames come from this meter (the ID appears in the hex data, byte-swapped). If nothing arrives: check 3.3 V and the pins, then move it closer to the meter and use an 868 MHz antenna (a 433 MHz board is weaker at 868 MHz).

## Notes

- Driver `q400` is wmbusmeters' driver for the Axioma W1. Besides `total_m3` it can give `total_forward_m3`, `total_backward_m3`, `volume_flow_m3h`, `flow_temperature_c`, `status`, `error_code`, `battery_pct` and the value at the last billing date (`consumption_at_set_date_m3`). Which ones arrive depends on what the utility configured in the meter.
- `external_components` follows upstream `main`. Pin it to a commit once it works.
