# eBUS Adapter

Reads the Vaillant aroTHERM plus heat pump over its eBUS wires, so Home Assistant gets temperatures, power, energy used and heat produced (for COP). Everything is local, without the Vaillant cloud.

The hardware is the ready-made **[eBUS Adapter Stick C6](https://adapter.ebusd.eu/v5-c6/stick.en.html)** with case, running ESPHome. It connects at the wall base of the sensoCOMFORT VRC 720/2 controller.

The first plan was a DIY board from JLCPCB. That design is kept as an alternative in **[diy-board.md](diy-board.md)**: circuit, simulation, parts and ordering. It was never ordered or built.

## Status

| Step | State |
|---|---|
| Choose the hardware: Stick C6 with case (item PIA24032P) | ✅ Dec 2026 |
| Order it | ✅ 28 Dec 2026, on backorder (€55 with shipping to Denmark) |
| Find the controller and its eBUS terminals | ✅ VRC 720/2, 2-hole terminal in the wall base |
| ESPHome config ([firmware/ebus-stick.yaml](firmware/ebus-stick.yaml)) | ✅ Compiles with ESPHome 2026.12.2, not run on a real Stick |
| Stick arrives | ⬜ |
| Wire it and see "eBUS signal: acquired" with the original firmware | ⬜ |
| ESPHome, listening only | ⬜ |
| ESPHome, asking for values | ⬜ |
| Energy dashboard / COP | ⬜ |
| Change settings from Home Assistant (hot water boost, setpoints) | ⬜ maybe |

## Why the ready-made Stick

| Option | Why (not) |
|---|---|
| **Stick C6 with case** | Chosen. Tested by the maker, isolated from the heat pump, small, and needs no printed case |
| Shield C6 | Same electronics, bigger, more pins and fits a Raspberry Pi. Not needed here |
| Shield C5 | Newest: 5 GHz Wi-Fi and more memory. Not needed here, and the ESPHome config is for the C6 |
| [DIY board](diy-board.md) | Untested on hardware, at least 5 boards per order, and needs its own case |

Not needed for any of them: the Ethernet module, a Raspberry Pi, or the paid micro-ebusd licence. The maker has a [comparison table](https://adapter.ebusd.eu/compare.en.html).

If the house already has a myVAILLANT internet gateway (VR 920, VR 921 or VR 940f), try [mypyllant](https://github.com/signalkraft/mypyllant-component) first. It needs no hardware, but it goes through the cloud.

## The plan in short

1. Connect the Stick with the firmware it arrives with and see that it hears the heat pump.
2. Put ESPHome on it.
3. If ESPHome disappoints, put the original firmware back and use the ebusd app ([Plan B](#plan-b-original-firmware--ebusd-app)).

## Setup

### 0. Have ready

- The Stick. The plug for the two eBUS wires is included.
- USB-C charger (5 V, 1 A is plenty) and a USB-C **data** cable (charge-only cables can't flash).
- 2 × Wago 221-413
- Thin 2-core cable, 2 × 0.5 mm², long enough from the controller to the Stick
- About 20 cm of single-core wire, 0.5 mm² or a bit thicker, cut in two
- Small flat screwdriver, wire stripper

### 1. Put the Stick on the Wi-Fi (original firmware)

1. Plug the Stick into the charger. Nothing is connected to the eBUS plug yet.
2. On a phone, join the Wi-Fi called `EBUS` (no password) and open http://192.168.4.1
3. **Config** tab → WIFI station/client: enter the home Wi-Fi name and password. The name is
   case-sensitive, and it must be a 2.4 GHz network. Save and reboot.
4. Find its new address in the router and open it in a browser.

### 2. Wiring

![wiring at the controller wall base](docs/wiring-stick.svg)

1. **Switch the heat pump off at its breaker.**
2. Take a photo of the controller's wall base before touching anything. Unclip the
   controller: two clips at the bottom, then lift it off.
3. Brown: press the slot at the terminal with the small screwdriver and pull the wire out.
   Put it in Wago A together with one short wire and one core of the new cable.
   Push the short wire's other end in where brown was.
4. Blue: the same with Wago B.
5. Pull gently on every wire. Tuck the Wagos into the hole behind the base.
6. New cable to the Stick's eBUS plug: one core per screw, either way round.
7. Clip the controller back on and switch the heat pump on. The controller must show its
   normal screen. If it doesn't, pull the eBUS plug out of the Stick. If it is still
   wrong, switch off again and check the Wagos and short wires.
8. The Stick's web page should say **eBUS signal: acquired**.

Don't use the socket on the back of the controller. Leave the cut yellow core alone.

### 3. Put ESPHome on it

You need the ESPHome Device Builder app in Home Assistant, version 2026.10 or newer.

1. Open **ESPHome** in Home Assistant, make a new device named `ebus-stick`, open its editor,
   replace everything with the contents of [firmware/ebus-stick.yaml](firmware/ebus-stick.yaml), and save.
   Fill in the secrets it needs, listed in [secrets.example.yaml](firmware/secrets.example.yaml).
2. **Pull the eBUS plug out of the Stick.** Unplug the Stick from the charger.
3. **Hold the Stick's button** while plugging it into the PC, then let go. That puts it in flash mode.
4. In ESPHome: Install → **Manual download** → the *factory* file.
5. In Chrome or Edge on the PC open https://web.esphome.io → Connect → choose
   "USB JTAG/serial debug unit" → Install → pick the file.
6. Unplug the Stick, put it back on the charger, and push the eBUS plug back in.
7. Home Assistant finds it under Settings → Devices & services. Add it. If it asks for a key,
   it is `ebus_api_key` in ESPHome's Secrets.

Later changes go over Wi-Fi. No more USB.

### 4. First listen, then ask

The config starts with `listen_only: true`: the Stick never sends anything.

- **LED blue** = listening mode. It stays blue even if the bus is silent, so use the log.
- In the ESPHome log look for lines like `passive frame: 0x.. -> 0x..`. That is the heating talking.
- Most values stay **unknown** in this mode, including power and kWh. That is normal.

When the log shows traffic, and the controller has been normal for a day:

1. Change `listen_only: true` to `false` and install over Wi-Fi.
2. LED green = traffic, red = nothing heard on the bus.
3. Values should appear within a few minutes.

The config only reads. It has no buttons or settings that change the heating.

### 5. Energy dashboard

Settings → Dashboards → Energy. The house total already includes the heat pump, so add
`Electricity heating` and `Electricity hot water` as **individual devices**, not as grid use.

## Plan B: original firmware + ebusd app

1. If ESPHome is on it: pull the eBUS plug, hold the button while plugging into the PC, open
   https://adapter.ebusd.eu/v5-c6/firmware.en.html in Chrome or Edge, install the newest version,
   and repeat step 1 of this guide.
2. In the Stick's web page, leave the eBUS settings as they are. Don't buy the "micro-ebusd" licence.
3. Give the Stick a fixed address in the router (address reservation).
4. Home Assistant app store: install **Mosquitto broker**, start it, and set up the MQTT integration.
5. App store → ⋮ → Repositories → add `https://github.com/LukasGrebe/ha-addons/` → install **eBUSd**.
6. Its settings: network device `ens:<stick address>:9999`, and add the option `--scanconfig`. Start it.
7. The log should say `device status: reset, supports info`. Values appear under the MQTT integration.
8. Optional heating controls: https://signalkraft.com/ebusd-vaillant-component/

Use one or the other. The Stick runs one firmware at a time.

## If something is wrong

| What you see | Try |
|---|---|
| Controller shows a communication error | Pull the eBUS plug out of the Stick. If it clears, the Stick or its config is the cause: check `inverted: true` on both pins |
| "eBUS signal" not acquired, or LED red | Loose wire in a Wago or in the Stick's plug |
| PC doesn't see the Stick | Other USB cable, and hold the button while plugging in |
| Can't join the Wi-Fi | Exact upper/lower case in the name, 2.4 GHz, closer to the access point |
| Some values stay unknown after step 4 | That heat pump model may not answer that question. Remove the sensor or try Plan B |

## Good to know

- The ESPHome part is the community project
  https://github.com/CommunityFirmware/esphome-ebus. It is new (October 2026) and written for this
  adapter family and the VRC 720. Its author used the larger Shield C6. The Stick has the same eBUS
  and LED pins in the maker's tables.
- The config was compiled with ESPHome 2026.12.2 on 28 December 2026, but not run on a real Stick.
- Maker's pages: [Stick](https://adapter.ebusd.eu/v5-c6/stick.en.html),
  [first steps](https://adapter.ebusd.eu/v5-c6/steps.en.html),
  [firmware](https://adapter.ebusd.eu/v5-c6/firmware.en.html)

## License

The Stick is a commercial product of the eBUS Adapter team; nothing of its design is in this repo. The DIY board files are CC BY-NC-SA 4.0, see [diy-board.md](diy-board.md#license).

Use at your own risk. A wrong connection or config can disturb the communication between the heat pump and its controller.
