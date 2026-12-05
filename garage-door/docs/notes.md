# Garage door: notes

Background, the options we looked at, and what's still unknown. The plan itself is in the [README](../README.md).

## The opener

- **Valport TS 100** ceiling operator with a belt rail. Valport is a Danish door brand ("din port – dit design").
- It looks like a rebadged **SEIP TS 100**: same grey body with a white end cap. Not confirmed.
- Today: one 433 MHz remote and a codepad on the wall. The code came lost with the house.
- The only visible connection is the 230 V plug into a ceiling socket. The low-voltage terminal block is assumed to be under the cover.

## What's likely on the board (to check against the photo)

Ceiling operators like this nearly always have:

- a **push-button / START** input: two terminals, and a momentary short (dry contact) steps the door through open → stop → close → stop
- **photocell / safety** inputs, bridged if no photocells are fitted
- often a **12 or 24 V DC accessory output** for photocells or a receiver
- a built-in radio receiver with a **learn/code button** to pair remotes, probably 433.92 MHz with rolling code
- a courtesy light

No manual text could be read so far (the PDFs below are scanned images).

## Options considered

| Option | Verdict |
|---|---|
| **Shelly Plus 1 on the push-button input + Zigbee door sensor** | ✅ Chosen. No changes to the opener, the remotes keep working, everything is local, and both parts are already in the house (Shelly Plus 1, Aqara sensor). |
| Shelly 1PM straight on the push-button input | ❌ Its output is mains-fed, not a dry contact: it would put 230 V on the opener's board. Only usable through an extra 230 V-coil relay. |
| ESP32 + relay/optocoupler + reed switches (ESPHome) | Fine and cheap (~€15), but more to build. Fallback if the Shelly doesn't fit, or if we want two reed switches (fully open + closed) wired in. |
| ratgdo / Konnected garage boards | ratgdo is made for Chamberlain/LiftMaster's protocol. Its dry-contact mode would work, but it's no better here than a Shelly Plus 1. |
| Copy the remote's 433 MHz signal (RF bridge, SDR) | ❌ Rolling code (most likely) can't be replayed. Pairing a new remote with the learn button is possible, but HA still needs the relay. |
| Smart plug on the 230 V cable | Can't trigger the door. Only useful as a "disable the opener" switch. |
| Reed switch on the Shelly's SW input | ❌ SW is at mains potential when the Shelly runs on 230 V, so the wires out to the door would be live. |
| Shelly BLU Door/Window (BLE, Plus 1 as gateway) | Would work. Not needed, since an Aqara Zigbee sensor is already on hand and ZHA already runs one. |

## Codepad

Once HA controls the door, the codepad isn't needed. If we want it back: re-pair it (or a new remote) using the board's learn button, or replace it. Do that after the board photo shows the receiver.

## Still unknown

- [ ] Terminal labels: push-button/START, photocells, accessory output and its voltage
- [x] Relay: Shelly Plus 1 (12 V DC, 24–48 V DC or 110–240 V AC). A Shelly 1PM is also on hand, not for this.
- [ ] Whether the Aqara sensor stays connected from the garage over Zigbee
- [ ] Whether photocells are fitted (or bridged)
- [ ] Learn button and radio type, for the codepad / new remote

## Sources

- [Seip TS 75, TS 100 installation instructions](https://manualmachine.com/seip/ts75/2593072-installation-instructions)
- [SEIP TS 75 manual (PDF)](https://ismartgate.com/manuals/SEIP_TS_75_manual.pdf)
- [Seip TS range of operators (PDF)](https://www.garagedoorsonline.co.uk/download/Seip%20TS%20range%20of%20operators.pdf)
- [SEIP TS 100 user manual](https://manuals.online/seip/garage-door-opener/ts-100/user-manual/2axwv)
