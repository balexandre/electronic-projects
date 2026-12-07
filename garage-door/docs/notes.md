# Garage door: notes

Background, the opener's board, the options we looked at, and what's still unknown. The plan itself is in the [README](../README.md).

## The opener

- **Valport TS 100** ceiling operator with a belt rail. Valport is a Danish door brand ("din port – dit design").
- Inside, it's a **SEIP TS 100**: the wiring label covers "TS 75 / TS 100 / SE 130 TS", and the control board is marked **M0920-V2**. Motor: ELVI 24 V, fed from a toroidal transformer.
- Today: one 433 MHz remote and a codepad on the wall. The code was lost with the house. Nothing is wired to the push-button terminals, so the codepad must talk to the opener by radio.
- Photos: [wiring label](photos/board-label.webp), [control board](photos/control-board.webp), [opener with the cover off](photos/opener-open.webp).

## Control board (from the label inside the cover)

External terminals, on the green block down the left edge, from top to bottom:

| Terminals | Label | What it is | On this opener |
|---|---|---|---|
| **A + B** | BT/BA/BTI, Gnd | **Push button + key switch** (dry contact, momentary) | Empty → **the Shelly goes here** |
| C + D | 8k2-A, Gnd | Photocell (8.2 kΩ safety input) | 8k2 resistor fitted = no photocell |
| E + F | 8k2-B, Gnd | Safety contact + wicket door | 8k2 resistor fitted = no contact |
| **G + H** | Uext +24 Vdc, Gnd | **External power supply, 24 V DC, max 200 mA** | Empty → **powers the Shelly** |
| I + J | LS-Test (+24 Vdc), Gnd | Photocell transmitter supply, for its self-test | Empty |
| K | Gnd, SEZ, SEA | Limit-switch unit (closed / open end stops), the grey ribbon-cable plug | Internal |

Internal terminals, on the right-hand side, all 230 V AC except 7 and 8:

| Terminals | What |
|---|---|
| 1, 2 + PE | 230 V supply (N blue, L brown) and earth |
| 3 + 4 | Transformer primary (2× black) |
| 5, 6 | Interior light (brown, blue) |
| 7, 8 | Transformer secondary, 24 V (white) |
| 9 | Motor plug |
| M + N | 230 V AC for external components |

On the board: **TEST/RUN** and **LERN/LEARN** buttons (top left), the radio receiver card ("HF-MODUL / RECEIVER CARD") with a wire antenna (ANT), a T1.6 A 250 V fuse, and three trimmers: closing force, opening force (KRAFT/PRESSURE, Zu/Close and Auf/Open), and how long the light stays on (LICHT/LIGHT, 60–240 s).

DIP switches (factory setting in brackets):

| DIP | Function |
|---|---|
| 1 | Automatic force measurement (ON) |
| 2 | Model: TS 75 = ON, TS 100 = OFF, SE 130 TS = OFF |
| 3 | Blinking pre-warning light before moving (OFF) |
| 4 | Full reversal into OPENING when it hits something (ON) |
| 5 | Special function, see the installation booklet (ON) |
| 6 | Side-hinged door (OFF) |

## Options considered

| Option | Verdict |
|---|---|
| **Shelly Plus 1 on the push-button input + Zigbee door sensor** | ✅ Chosen. The Shelly runs off the opener's own 24 V output (G+H), so there's no extra 230 V wiring. The remotes keep working, everything is local, and both parts are already in the house (Shelly Plus 1, Aqara sensor). |
| Shelly 1PM straight on the push-button input | ❌ Its output is mains-fed, not a dry contact: it would put 230 V on the opener's board. Only usable through an extra 230 V-coil relay. |
| ESP32 on G+H power, transistor/opto on A, reading the limit switches (K: SEZ/SEA) | Possible upgrade: true open / closed / moving from the opener's own end stops, so no door sensor is needed. Measure the voltage on SEZ and SEA against Gnd first (it's not on the label). More to build, so it's a fallback. |
| ratgdo / Konnected garage boards | ratgdo is made for Chamberlain/LiftMaster's protocol. Its dry-contact mode would work, but it's no better here than a Shelly Plus 1. |
| Copy the remote's 433 MHz signal (RF bridge, SDR) | ❌ Rolling code (most likely) can't be replayed. HA needs the relay anyway. |
| Smart plug on the 230 V cable | Can't trigger the door. Only useful as a "disable the opener" switch. |
| Reed switch on the Shelly's SW input | ❌ On DC, SW triggers when it's connected to +, so it can't simply read a switch to Gnd. On 230 V, it would sit at mains potential. The Zigbee sensor avoids both problems. |
| Shelly BLU Door/Window (BLE, Plus 1 as gateway) | Would work. Not needed, since an Aqara Zigbee sensor is already on hand and ZHA already runs one. |

## Codepad and remotes

The board has a **LERN/LEARN** button and a plug-in receiver card, so new remotes can be paired: press LEARN, then the remote's button. Check this against the installation booklet. The codepad itself still needs its own code to send anything. Its model, on the back or under the battery cover, would tell us how to reset it. Once HA controls the door, the codepad isn't needed.

## Still unknown

- [x] Terminal labels: A+B push button, G+H 24 V DC 200 mA, C–F safety inputs (see the table above)
- [x] Relay: Shelly Plus 1 (12 V DC, 24–48 V DC or 110–240 V AC). A Shelly 1PM is also on hand, not for this.
- [x] Photocells: none fitted (C+D and E+F bridged with 8k2 resistors)
- [ ] Shelly Wi-Fi signal inside the opener's housing (steel back plate)
- [ ] Whether the Aqara sensor stays connected from the garage over Zigbee
- [ ] Codepad model, if we want it back
- [ ] Voltage on the limit-switch lines SEZ/SEA (only needed for the ESP32 option)

## Sources

- The wiring label inside the opener's cover ([photo](photos/board-label.webp))
- [Seip TS 75, TS 100 installation instructions](https://manualmachine.com/seip/ts75/2593072-installation-instructions)
- [SEIP TS 75 manual (PDF)](https://ismartgate.com/manuals/SEIP_TS_75_manual.pdf)
- [Seip TS range of operators (PDF)](https://www.garagedoorsonline.co.uk/download/Seip%20TS%20range%20of%20operators.pdf)
- [SEIP TS 100 user manual](https://manuals.online/seip/garage-door-opener/ts-100/user-manual/2axwv)
