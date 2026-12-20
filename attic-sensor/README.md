# Attic Sensor

An IKEA VINDSTYRKA in the attic, so Home Assistant has temperature and humidity from up there all year. The attic is unheated (the insulation lies on the attic floor), so it gets cold in winter and hot in summer with little air movement. A year of data shows whether network gear can live there: a managed switch already does, and the camera NVR (rated 0–40 °C) went inside the house instead because nobody knew how hot the attic gets.

The VINDSTYRKA runs on USB power, so in ZHA it is a **Zigbee router**, not a sleepy end device. That also strengthens the Zigbee mesh in the attic and out towards the garden and the garage.

The holder is printed and screwed to a face of a roof truss member, beside the walkway, so nothing sticks out into the walkway or towards the roof. There are two holders to print and compare: the [back-mount holder](#holder) (the sensor's back against the beam, for the 45 mm face) and the [side-mount holder](#side-mount-holder) (the sensor's left side against the beam with the display facing out along it, for the 95 mm face).

## Status

| Step | State |
|---|---|
| Idea, choose the sensor (VINDSTYRKA, already owned) | ✅ Done, Dec 2026 |
| Holder for a 45 × 95 mm truss beam | 🟡 Designed (v1), to print and test fit |
| Side-mount holder (second variant, 95 mm face) | 🟡 Designed, to print and compare with v1 |
| Print both fit tests, check the sensor drops in and the plug passes | ⬜ |
| Print both holders, pick the one that suits the beam and the display | ⬜ |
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

## Side-mount holder

![Side-mount holder, plate on the left](docs/side-preview.png) ![With the sensor (grey box)](docs/side-preview-with-sensor.png)

The second variant. The plate screws to the beam on the sensor's **left side**, and the display faces forward, along the beam, at 90° to the plate. The sensor slides in from the top and lifts straight out, no tools. The source is [enclosure/vindstyrka-side-holder.solidcraft](enclosure/vindstyrka-side-holder.solidcraft) (parametric, SolidCraft); the STEP file is for other CAD tools. It uses the same sizes and style as v1.

| File | Print | What it is |
|---|---|---|
| `side-fit-test.stl` | upright, as it hangs, **print first** | The bottom 30 mm: ledges, plug opening, the lower screw hole and its screwdriver hole. Check that the sensor's base drops in and the plug passes |
| `side-holder.stl` | upright, as it hangs, no supports | The holder |
| `vindstyrka-side-holder.step` | — | The holder for other CAD tools |

- Overall 70 wide (along the beam face) × 64.8 deep (out from the beam) × 122.4 mm tall. The cradle is about 65 mm along the plate, so it suits the **95 mm beam face**: there the 70 mm plate leaves 12.5 mm of wood on each side. On the 45 mm face the cradle would stick out about 10 mm on each side, and the plate 12.5 mm. The plate width is the parameter `pl_w`.
- **Fit:** the pocket is 52.8 × 59.8 mm for the 52 × 59 mm body, 0.4 mm per side (`clr`). The sensor sits on two ledges at the front and back edges.
- **Air:** a 5 mm chimney (`gap`) between the plate and the sensor's perforated left side, open at the top and the bottom, so warm air rises past it instead of being trapped against the plate. The front is open apart from two 5 mm corner lips, so the display shows. The back and right walls each have two large windows with pointed tops, and the top is open.
- **Cable:** the floor is open 52.8 × 49.8 mm between the two ledges, so the USB-C plug fits either way round wherever the port sits in the base. The cable leaves straight down through the open bottom.
- **Screws:** two countersunk holes on the plate's centre line, for 4 mm wood screws (4 × 30 or longer): one above the sensor, one below the ledges. Both are reached from the front of the plate with a straight screwdriver. The top one is above the cradle walls. The bottom one is reached through the 10 mm round hole in the right wall, straight across from it. Screw the empty holder on first.
- **Printing: PETG, not PLA**, for the same reason as v1 (summer heat under the roof). Print it upright on its bottom edge, **no supports**. Nothing hangs out flatter than 45°: the windows have pointed 45° tops, the ledges have 45° undersides, and the screw holes and the screwdriver hole are teardrops with a 45° point at the top. 3 walls or more.

Parameters to change in the CAD file: `pl_w` (plate width, 70 mm), `gap` (chimney, 5 mm), `clr`, `s_w`/`s_d`/`s_h` (the sensor), `side_h` (wall height, 55 mm), `scr_d`/`cs_d` (screw hole and countersink), `acc_d` (screwdriver hole, 10 mm). The bodies `SensorDummy`, `PlugDummy`, `PlugDummy2`, `DriverTop` and `DriverBottom` are only for checking; `FitTest` is the holder cut to its bottom 30 mm and follows it.

Checks run on the side-mount holder:

| Check | Result |
|---|---|
| Holder vs a 52 × 59 × 87 mm sensor | no overlap; 0.4 mm gap on the plate side (ribs), the right wall, the front lips and the back wall; the sensor rests on the ledges |
| Chimney | 5.4 mm from the plate face to the sensor's left side (`gap` + `clr`) |
| USB-C plug, 12 × 7 mm, both ways round (near the back and near the front) | no overlap, 1.9 mm clear of the ledges, passes out of the bottom |
| Screw holes (hole check) | 2 × Ø4.5 mm through, Ø9 mm 90° countersink, on the centre line at Z −11 and +95.4 (sensor from 0 to 87) |
| Screwdriver reach | a Ø9 mm rod from each hole straight out 80 mm in front of the plate touches nothing: the bottom one passes the Ø10 mm hole in the right wall, the top one passes 3.9 mm above the sensor |
| Thinnest wall | 1.75 mm, where the countersinks are; nothing under 1.5 mm |
| Overhangs at 45° (upright, +Z) | no faces flagged. The 4 lower parts of the round holes can't be measured by the check; the teardrops end them at their 45° tangent points |
| Rebuild | changing `pl_w` to 90 and `clr` to 0.6 rebuilds with no errors (box ±45 mm wide, 0.6 mm gaps, holes follow), then set back |

**Print both holders and compare:** the fit, how easily the sensor lifts out, and which one suits the beam where it goes. The side mount keeps the display readable from the walkway when it is on the side of a beam that runs along it.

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
| `enclosure/` | Both holders and their fit tests: CAD, STEP and STL (`vindstyrka-holder.*`, `holder.stl`, `fit-test.stl` for the back mount; `vindstyrka-side-holder.*`, `side-holder.stl`, `side-fit-test.stl` for the side mount) |
| `docs/` | Holder previews (`preview-*.png` back mount, `side-preview*.png` side mount) |
