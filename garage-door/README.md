# Garage Door

Open, close and see the state of the garage door from Home Assistant. The opener is a **Valport TS 100** ceiling operator; inside, it's a **SEIP TS 100** (control board M0920-V2). It came with the house: a 433 MHz remote and a radio codepad whose code nobody knows.

The plan doesn't touch the opener's electronics. A **Shelly Plus 1** inside the opener runs off the opener's own 24 V output and "presses" its push-button input. Meanwhile a **Zigbee door sensor** on the door reports open or closed. Home Assistant combines the two into one `cover` entity (device class `garage`). The remotes keep working as before.

## Status

| Step | State |
|---|---|
| Idea and approach | ✅ Done, Dec 2026 |
| Photo of the opener's terminal block | ✅ Push button on A+B, 24 V DC (200 mA) on G+H, no photocells ([notes](docs/notes.md#control-board-from-the-label-inside-the-cover)) |
| Pick the relay | ✅ Shelly Plus 1 (a Shelly 1PM is also on hand, but its output isn't a dry contact) |
| Pair the Aqara door sensor | ✅ Paired in ZHA, works from the garage |
| Wire the Shelly Plus 1 (A+B, G+H), set it up (below) | ✅ Wi-Fi −53 dBm inside the housing |
| HA package: [ha/garage-door.yaml](ha/garage-door.yaml) | ✅ Running, Dec 2026 |
| Floor-plan icon + "left open" notification | ✅ Door icon and door line turn amber while open; push after 15 min with a Close button |
| Optional: re-pair the codepad or a new remote via the board's learn button | ⬜ |

## Where things are

- [docs/notes.md](docs/notes.md): the opener, all its terminals and DIP switches, options considered, what's still unknown, manual links
- [docs/photos/](docs/photos/): the wiring label, the control board, the opener with the cover off
- [ha/garage-door.yaml](ha/garage-door.yaml): Home Assistant package (cover + "left open" notification)

## Parts

| Part | Why |
|---|---|
| Shelly Plus 1 (already have) | Its relay is a **dry contact** (potential-free), so it can short the push-button terminals like a wall button does. |
| Aqara door/window sensor MCCGQ11LM (already have) | Closed / not closed, over Zigbee (ZHA). Battery, no wires to the door. |
| 4 short wires (0.5 mm², e.g. bell wire) | Shelly to terminals A, B, G, H. |

**Not the Shelly 1PM.** Its output O is fed from mains L inside the Shelly (it's not a dry contact). Wired to the push-button terminals, it would put 230 V on the opener's low-voltage board. It would only work through an extra relay with a 230 V coil.

**Door state comes from the Zigbee sensor**, not the Shelly's SW input: on DC, SW triggers when it's connected to +, so it can't read a switch to Gnd.

## Wiring

![Wiring label](docs/photos/board-label.webp)

**Unplug the opener first.** Everything below is on the green terminal block on the left of the board, all 24 V or less. Nothing connects to the 230 V side.

```
Shelly Plus 1                     SEIP TS 100 board (M0920-V2), left terminal block
  L   (+ supply)  ──────────────  G   Uext +24 Vdc   (max 200 mA; the Shelly uses ~50 mA)
  N   (− supply)  ──────────────  H   Gnd
  I   (relay)     ──────────────  A   BT  (push button)
  O   (relay)     ──────────────  B   Gnd
  SW              not connected
```

- The Shelly Plus 1 runs on 24–48 V DC with **+ on L and − on N**.
- Its relay (I–O) is a dry contact: closing it shorts A to B, exactly like a wall button.
- Leave C–F as they are: the 8k2 resistors on them tell the board that the safety inputs are fine.
- Put the Shelly inside the housing if there's room, or in a small box beside it with the four wires through one of the grommets. The board sits on a steel plate, so **check the Shelly's Wi-Fi signal** (RSSI in its web page) before closing the cover. If it's below about −80 dBm, move it outside the housing.

The opener's single-button logic steps on every pulse: open → stop → close → stop → open. The Shelly only gives it a short pulse, just like pressing the wall button.

## Shelly setup (Shelly app or its web page)

- **Auto off: 1 s**, so turning the relay on gives one pulse. Without it, the relay stays on and the next press only switches it off.
- **Power-on default: OFF**, so a power cut never moves the door.
- **Input mode: detached** (nothing on SW).
- Add it to HA with the Shelly integration. Named "Garage door" in the Garage area, it shows up as `switch.garage_garage_door`.
- These can also be set over its local API: `POST /rpc` with `Switch.SetConfig`, `{"id":0,"config":{"auto_off":true,"auto_off_delay":1,"initial_state":"off","in_mode":"detached"}}`.

## Door sensor

- Body on the frame or rail, magnet on the top door panel, so it reads **closed** only when the door is fully down.
- In ZHA, named "Garage door sensor", it shows up as `binary_sensor.garage_garage_door_position` (`on` = open).
- In practice: the sensor reads open about 1 s after the pulse, a full close takes about 13 s, and the contact bounces once at the bottom (harmless).
- Aqara sensors stay connected only through some Zigbee routers. If it drops off in the garage, add a mains-powered Zigbee plug on the way.

## Home Assistant

[ha/garage-door.yaml](ha/garage-door.yaml) is the package running at home: drop it in `/config/packages/` and change `notify.mobile_app_your_phone` to your phone. It adds:

- `cover.garage_door`: open / close / stop buttons and the state. Open only pulses if the door is closed, and close only if it's open, so a button press never sends the door the wrong way.
- A push when the door has been open for 15 minutes, with a **Close it** button. The push disappears once the door closes.

## Safety

- **No photocells are fitted** (C+D are bridged with an 8k2 resistor). When closing, the only protection is the opener's force detection, with DIP 1 (automatic force measurement) and DIP 4 (full reversal) ON. So close from HA only when you know nothing is under the door. A SEIP-compatible 8k2 photocell on C+D (with I+J for its self-test) would close that gap.
- DIP 3 turns on a blinking pre-warning before the door moves. Worth trying for remote closing; check what it actually flashes.
- Don't make HA close the door by itself without warning: if you add an auto-close, flash a light or beep first.
- Unplug the opener before opening the cover.
