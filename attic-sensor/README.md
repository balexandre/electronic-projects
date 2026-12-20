# Attic Sensor

An IKEA VINDSTYRKA in the attic, so Home Assistant has temperature and humidity from up there all year. The attic is unheated (the insulation lies on the attic floor), so it gets cold in winter and hot in summer with little air movement. A year of data shows whether network gear can live there: a managed switch already does, and the camera NVR (rated 0–40 °C) went inside the house instead because nobody knew how hot the attic gets.

The VINDSTYRKA runs on USB power, so in ZHA it is a **Zigbee router**, not a sleepy end device. That also strengthens the Zigbee mesh in the attic and out towards the garden and the garage.

The holder is printed and screwed to the front or back face of a roof truss member, beside the walkway, so nothing sticks out into the walkway or towards the roof.

## Status

| Step | State |
|---|---|
| Idea, choose the sensor (VINDSTYRKA, already owned) | ✅ Done, Dec 2026 |
| Holder for a 45 × 95 mm truss beam | 🟡 Designed (v1), to print and test fit |
| Print the fit test, check the sensor drops in and the plug passes | ⬜ |
| Print the holder, screw it to the beam, USB power up there | ⬜ |
| Pair in ZHA, area Attic | ⬜ |
| A summer of data: max temperature vs the gear's ratings | ⬜ |

## Holder

![Holder, from the front](docs/preview-front.png) ![With the sensor (grey box) and a USB-C plug](docs/preview-with-sensor.png)

A U-shaped cradle with a back plate that screws to the beam. The sensor slides in from the top and rests on two ledges; two thin lips at the front corners keep it from falling forward. Lift it straight up to take it out, no tools. The source is [enclosure/vindstyrka-holder.solidcraft](enclosure/vindstyrka-holder.solidcraft) (parametric, SolidCraft); the STEP file is for other CAD tools. Sensor sizes come from [boards.md](../boards.md).

| File | Print | What it is |
|---|---|---|
| `fit-test.stl` | upright, as it hangs, **print first** | The bottom 33 mm of the holder: ledges, lips, plug opening and the lower screw hole. Check that the sensor's base drops in and the plug passes |
| `holder.stl` | upright, as it hangs, no supports | The holder |

- Overall 58.8 wide × 66.3 deep (out from the beam) × 121.4 mm tall. The back plate is 58.8 mm wide around the sensor and 41 mm wide at the two screw tabs, so on a **45 mm beam face** the tabs stay on the wood and the cradle sticks out about 7 mm on each side, centred.
- **Fit:** the pocket is 52.8 × 59.8 mm for the 52 × 59 mm body, 0.4 mm per side (`clr`). If the fit test is tight or loose, change `clr` and re-export.
- **Air:** the front is open apart from the two 5 mm corner lips, the top and bottom are open, and each side wall has two large windows with pointed tops. The back of the sensor is the only face against plastic.
- **Cable:** the floor is only two 5 mm ledges at the sides, so the bottom is open 42.8 × 59.8 mm: the USB-C plug fits wherever the port sits, and lifts out with the sensor. The cable leaves downwards between the side walls.
- **Screws:** two countersunk holes on the centre line, for 4 mm wood screws (4 × 30 or longer): one in the tab above the sensor, one below the ledges. Both are clear of the sensor, so screw the empty holder on first.
- **Printing: PETG, not PLA.** Under the roof in summer the air can get past 50 °C, and PLA softens at about 55–60 °C, so a PLA holder would sag. PETG holds its shape to about 70–80 °C. Print it upright on its bottom edge, **no supports**. Nothing hangs out flatter than 45°: the side windows have pointed 45° tops instead of flat bridges, and the two screw holes are teardrops (a 45° point at the top) with 90° countersinks. 3 walls or more.

Parameters to change in the CAD file: `beam_w` (the beam face, 45 mm; the screw tabs are `beam_w - 4`), `clr`, `s_w`/`s_d`/`s_h` (the sensor), `side_h` (side wall height, 55 mm), `scr_d`/`cs_d` (screw hole and countersink). The bodies `SensorDummy`, `PlugDummy` and `PlugDummy2` are only for checking the fit; `FitTest` is a trimmed copy of `Holder` and follows it.

Checks run on v1: no overlap between the holder and a 52 × 59 × 87 mm sensor, 0.4 mm gap on every side; two 12 × 7 mm plug blocks (either way round, near the back and near the front) clear the holder by more than 5 mm; holes 4.5 mm with a 9 mm 90° countersink at Z −9 and +95.4 (sensor from 0 to 87); thinnest wall 1.75 mm, where the countersinks are; no face flatter than 45° in the print direction (the overhang check only finds 0.2 mm² slivers at 48° where each teardrop meets its hole); it rebuilds after changing `beam_w` and `clr`.

## Where to put it

Which way it faces doesn't matter: indoors under a roof there's no sun on it, so north versus south makes no difference. What matters is the height and what's next to it:

- Put it at the height where network gear would go, beside the walkway. Air right under the roof boards is the hottest in the attic, and the insulated floor is the coolest.
- Keep it clear of anything that makes heat (the switch, chargers, the heat pump's sub-board), unless you want to know how warm it gets next to that thing.
- Keep it out of any roof window's sunlight and away from draughts at the eaves.

## Home Assistant (ZHA)

1. Power it from a USB-C charger (5 V, 1 A is plenty) in the attic.
2. In HA: **Settings → Devices & services → ZHA → Add device**. Put the VINDSTYRKA in pairing mode as IKEA's manual says. Pair it **where it will live**, so it joins through the nearest router.
3. Name it "Attic air" and put it in the area Attic.

What it gives: **temperature**, **humidity**, **PM2.5** (µg/m³) and a **VOC index** (1–500, 100 is normal), plus identify and firmware update. Temperature and humidity are what this project is for; PM2.5 and VOC are a bonus (dust when someone is up there, the insulation).

Once it's in, check the Zigbee map (ZHA's visualisation): garden and garage devices should start routing through it.

For the gear question, the useful numbers are the long-term statistics: the daily max in July and the daily min in January. A statistics card with `max` over the last year answers "can the NVR go up there".

## Its own limits

The VINDSTYRKA is an indoor device. Check the operating temperature in IKEA's manual before relying on summer readings: if the attic goes much past about 40 °C, it may read wrong, drift, or shorten its life. If the first summer gets close to its limit, move it lower or out of the attic for July and August. Condensation in winter is the other risk: if humidity sits near 100 % for days, that is a finding on its own (ventilation), and the sensor should not stay there.

## Where things are

| Path | What's in it |
|---|---|
| `enclosure/` | Holder and fit test: CAD, STEP and STL |
| `docs/` | Holder previews |
