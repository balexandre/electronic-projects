# Notes

## The controller

Wavin AHC 9000, 16 channels, made by Jablotron (their AC-116). Works with wireless and wired AHC 9000 room thermostats. The screw terminals `+U A B GND` are the **wired thermostat bus**, not Modbus. Modbus is on the two RJ45 sockets underneath.

## RJ45 Modbus port

From Wavin's technical note 1422-3-2014 "Modbus kommunikation", and the same in dkjonas' schematic and the module's README:

| Pin (T568B colour) | Signal |
|---|---|
| 1 orange/white, 2 orange | GND |
| 3 green/white | B (Modbus −) |
| 4, 5 | not used |
| 6 green | A (Modbus +) |
| 7 brown/white, 8 brown | **+24 V** |

- Both sockets are on the same bus; either works.
- Not galvanically isolated (Wavin note).
- No maximum current is documented for the 24 V. An ESP32-C3 draws well under 100 mA at 5 V, i.e. ~20–30 mA from 24 V through a buck.
- No source mentions termination or bias resistors. With a 1 m cable they shouldn't be needed.

## Protocol

From the Jablotron "AC-116 Modbus Register Map" (copy in the component repo):

- Modbus RTU, **38400 baud, 8N1**.
- Every unit answers on **address 1**; chained units (up to 3) also get 2–4.
- **Manufacturer-specific function codes**: `0x43` read, `0x44` write, `0x45` masked write, addressed by category/page/index. So HA's built-in Modbus integration and generic Modbus tools **can't** talk to it; it needs a dedicated component.
- Firmware MC61015 or newer. The INFO category holds the software version, so it can be read once connected.

## The manifold

8 of the 16 channels are in use (LEDs 1–8 lit). The blue actuators are numbered 1–8, and the supply manifold's flow valves are labelled by room. Check each actuator's channel on the `Wavin zone topology` sensor before naming zones in HA.

| Actuator | Room (as written on the manifold) |
|---|---|
| 1 | Værelse v. indgang |
| 2 | Værelse (second word unclear) |
| 3 | Soveværelse |
| 4 | Stue 2 |
| 5 | Værelse v. stue |
| 6 | Køkken |
| 7 | Stue 1 |
| 8 | Gang |

Stue 1 and Stue 2 are probably on one thermostat, so they'd show up as one zone `(4+7)`.

## Other projects (not used)

| Project | Why not |
|---|---|
| [dkjonas/Wavin-AHC-9000-mqtt](https://github.com/dkjonas/Wavin-AHC-9000-mqtt) | The original (ESP8266 + MAX3072E, MQTT). Dormant since 2022. Its schematic is where the pinout above was first confirmed |
| [pornstrup/WAVIN-AHC-9000-…-homekit](https://github.com/pornstrup/WAVIN-AHC-9000-Floor-Heating---Home-assistant-compatible-homekit) | A 2019 fork of dkjonas with status LEDs and a printed box. Same MQTT firmware, no HomeKit code (HomeKit would go through HA's HomeKit Bridge anyway) |
| [heinekmadsen/esphome_wavinahc9000v3](https://github.com/heinekmadsen/esphome_wavinahc9000v3) | Older ESPHome component with per-channel YAML; replaced by v4 |
| [jascdk/wavin_ahc9000_advanced_mqtt](https://github.com/jascdk/wavin_ahc9000_advanced_mqtt) | MQTT gateway with extras (boost, vacation, valve exercise). Also bundles AHC firmware files if the controller ever needs an update |
| [djerik/wavinsentio-ha](https://github.com/djerik/wavinsentio-ha) | For the **Sentio**, a different (cloud) controller. Doesn't work with the AHC 9000 |

## Sources

- Wavin AHC 9000 installation manual (Danish): https://mediahub.wavin.com/m/3af5478834e491ad/original/Wavin-AHC-9000-styreenhed-til-gulvvarme-1-16-kredse.pdf
- Wavin technical note, Modbus: https://github.com/Japanuspus/wavin-esphome/blob/master/reference/Wavin_AHC_9000_CTS_Modbus_technical_note.pdf
- AC-116 register map: https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/main/Wavin%20Modbus%20specification%20AHC9000%20direkte.pdf
- Visility application note (Modbus on by default, address 1): https://www.visility.com/media/ewuhr1gb/visility-applikationnote-wavin-gulvvarmestyring-v1-2.pdf
