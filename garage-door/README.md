# Garage Door

Open, close and see the state of the garage door from Home Assistant. The opener is a **Valport TS 100** ceiling operator; it looks like a rebadged **SEIP TS 100**. It came with the house: a 433 MHz remote and a codepad whose code nobody knows. The only cable you can see is the 230 V plug.

The plan doesn't touch the opener's electronics. A **Shelly Plus 1** relay "presses" the opener's wall push-button input, and a **Zigbee door sensor** on the door reports open or closed. Home Assistant combines the two into one `cover` entity (device class `garage`). The remotes keep working as before.

## Status

| Step | State |
|---|---|
| Idea and approach | ✅ Done, Dec 2026 |
| Photo of the opener's terminal block (cover off, **unplugged**) | ⬜ Find the push-button/START terminals and any 12/24 V accessory output |
| Pick the relay | ✅ Shelly Plus 1 (a Shelly 1PM is also on hand, but its output isn't a dry contact) |
| Pair the Aqara door sensor, test Zigbee reach from the garage for a day | ⬜ |
| Wire the Shelly Plus 1 to the push-button terminals, set it up (below) | ⬜ |
| HA package: [ha/garage-door.yaml](ha/garage-door.yaml) | 🟡 Written, entity IDs to fill in |
| Dashboard tile + "left open" notification | ⬜ |
| Optional: re-pair the codepad or a new remote via the board's learn button | ⬜ |

## Where things are

- [docs/notes.md](docs/notes.md): the opener, options considered, what's still unknown, manual links
- [ha/garage-door.yaml](ha/garage-door.yaml): Home Assistant package (cover + "left open" notification)

## Parts

| Part | Why |
|---|---|
| Shelly Plus 1 (already have) | Its relay is a **dry contact** (potential-free), so it can short the push-button terminals like a wall button does. |
| Aqara door/window sensor MCCGQ11LM (already have) | Closed / not closed, over Zigbee (ZHA). Battery, no wires to the door. |
| 2-core bell wire, Wago connectors, small box | Shelly to opener, a tidy mount on the ceiling. |

**Not the Shelly 1PM.** Its output O is fed from mains L inside the Shelly (it's not a dry contact). Wired to the push-button terminals, it would put 230 V on the opener's low-voltage board. It would only work through an extra relay with a 230 V coil.

**No reed switch on the Shelly's SW input.** When the Shelly runs on 230 V, SW sits at mains potential, so the wires out to the door would be live. That's why the door state comes from the Zigbee sensor.

## Wiring (to confirm against the board photo)

```
Shelly Plus 1                    Valport / SEIP TS 100 control board
  I  (relay in)  ───────────────  PUSH-BUTTON / START terminal A
  O  (relay out) ───────────────  PUSH-BUTTON / START terminal B (common / GND)
  L, N  ── 230 V AC supply        (or from the board's accessory output, if it
                                   has one: the Plus 1 also runs on 12 V DC
                                   or 24–48 V DC)
  SW  not connected
```

The opener's single-button logic steps on every pulse: open → stop → close → stop → open. The Shelly only gives it a short pulse, just like pressing the wall button.

## Shelly setup (Shelly app or its web page)

- **Auto off: 0.5 s**, so turning the relay on gives one pulse.
- **Power-on default: OFF**, so a power cut never moves the door.
- **Input mode: detached** (nothing on SW).
- Add it to HA with the Shelly integration: it shows up as a switch, e.g. `switch.garage_door_relay`.

## Door sensor

- Body on the frame or rail, magnet on the top door panel, so it reads **closed** only when the door is fully down.
- In ZHA it shows up as `binary_sensor.<name>_opening` (`on` = open).
- Aqara sensors stay connected only through some Zigbee routers. If it drops off in the garage, add a mains-powered Zigbee plug on the way.

## Home Assistant

[ha/garage-door.yaml](ha/garage-door.yaml) is a package: drop it in `/config/packages/` and put the two entity IDs in. It adds:

- `cover.garage_door`: open / close / stop buttons and the state. Open only pulses if the door is closed, and close only if it's open, so a button press never sends the door the wrong way.
- An automation that notifies when the door has been open for 15 minutes.

## Safety

- Keep the opener's photocells and its auto-reverse working. The Shelly only replaces a button press.
- Don't make HA close the door by itself without warning: if you add an auto-close, flash a light or beep first.
- Unplug the opener before opening the cover.
