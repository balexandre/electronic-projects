# Attic Sensor

An IKEA VINDSTYRKA in the attic, so Home Assistant has temperature and humidity from up there all year. The attic is unheated (the insulation lies on the attic floor), so it gets cold in winter and hot in summer with little air movement. A year of data shows whether network gear can live there: a managed switch already does, and the camera NVR (rated 0–40 °C) went inside the house instead because nobody knew how hot the attic gets.

The VINDSTYRKA runs on USB power, so in ZHA it is a **Zigbee router**, not a sleepy end device. That also strengthens the Zigbee mesh in the attic and out towards the garden and the garage.

The holder is printed and screwed to the 95 mm face of a roof truss member, beside the walkway, so nothing sticks out into the walkway or towards the roof. The sensor's **vents are all on its back** (two denser clusters: a small one in the upper middle and a round grille lower down), so the holder holds it by its left side and leaves the back in open air.

## Status

| Step | State |
|---|---|
| Idea, choose the sensor (VINDSTYRKA, already owned) | ✅ Done, Dec 2026 |
| Back-mount holder (v1) | ❌ Retired, Dec 2026: it put the vented back against the beam |
| Side-mount holder for the 95 mm face of a 45 × 95 mm truss beam | 🟡 Designed, back left open, to print and test fit |
| Print the fit test, check the sensor drops in and the plug passes | ⬜ |
| Print the holder, screw it to the beam, USB power up there | ⬜ |
| Pair in ZHA, area Attic | ⬜ |
| A summer of data: max temperature vs the gear's ratings | ⬜ |

## Holder (side mount)

![Side-mount holder, plate on the left](docs/side-preview.png) ![With the sensor (grey box)](docs/side-preview-with-sensor.png)

The plate screws to the beam on the sensor's **left side**, and the display faces forward, along the beam, at 90° to the plate. The vented back faces the other way along the beam, into open air. The sensor slides in from the top and lifts straight out, no tools. The source is [enclosure/vindstyrka-side-holder.solidcraft](enclosure/vindstyrka-side-holder.solidcraft) (parametric, SolidCraft); the STEP file is for other CAD tools. Sensor sizes come from [boards.md](../boards.md).

| File | Print | What it is |
|---|---|---|
| `side-fit-test.stl` | upright, as it hangs, **print first** | The bottom 30 mm: ledges, plug opening, the lower screw hole and its screwdriver hole. Check that the sensor's base drops in and the plug passes |
| `side-holder.stl` | upright, as it hangs, no supports | The holder |
| `vindstyrka-side-holder.step` | — | The holder for other CAD tools |

- Overall 70 wide (along the beam face) × 64.8 deep (out from the beam) × 122.4 mm tall. The cradle is about 65 mm along the plate, so it suits the **95 mm beam face**: there the 70 mm plate leaves 12.5 mm of wood on each side. On the 45 mm face the cradle would stick out about 10 mm on each side, and the plate 12.5 mm. The plate width is the parameter `pl_w`.
- **Fit:** the pocket is 52.8 × 59.8 mm for the 52 × 59 mm body, 0.4 mm per side (`clr`). The sensor sits on two ledges at the front and back edges. If the fit test is tight or loose, change `clr` and re-export.
- **Air:** the back, where all the vents are, is open apart from two 5 mm corner lips (they cover only the outer 4.6 mm of each edge, about 11 % of the face, from the bottom up to 55 mm) and a bar below the sensor. The front is open the same way, so the display shows. The right wall has two large windows with pointed tops, the top is open, and a 5 mm gap (`gap`) between the plate and the sensor's left side, open at the top and the bottom, lets air rise past it.
- **Cable:** the floor is open 52.8 × 49.8 mm between the two ledges, so the USB-C plug fits either way round wherever the port sits in the base. The cable leaves straight down through the open bottom.
- **Screws:** two countersunk holes on the plate's centre line, for 4 mm wood screws (4 × 30 or longer): one above the sensor, one below the ledges. Both are reached from the front of the plate with a straight screwdriver. The top one is above the cradle walls. The bottom one is reached through the 10 mm round hole in the right wall, straight across from it. Screw the empty holder on first.
- **Printing: PETG, not PLA.** Under the roof in summer the air can get past 50 °C, and PLA softens at about 55–60 °C, so a PLA holder would sag. PETG holds its shape to about 70–80 °C. Print it upright on its bottom edge, **no supports**. Nothing hangs out flatter than 45°: the windows have pointed 45° tops instead of flat bridges, the ledges have 45° undersides, and the screw holes and the screwdriver hole are teardrops with a 45° point at the top. 3 walls or more.

Parameters to change in the CAD file: `pl_w` (plate width, 70 mm), `gap` (chimney, 5 mm), `clr`, `s_w`/`s_d`/`s_h` (the sensor), `side_h` (wall height, 55 mm), `scr_d`/`cs_d` (screw hole and countersink), `acc_d` (screwdriver hole, 10 mm). The bodies `SensorDummy`, `PlugDummy`, `PlugDummy2`, `DriverTop` and `DriverBottom` are only for checking; `FitTest` is the holder cut to its bottom 30 mm and follows it.

Checks run on the side-mount holder:

| Check | Result |
|---|---|
| Holder vs a 52 × 59 × 87 mm sensor | no overlap; 0.4 mm gap at the plate-side ribs, the right wall, the front lips and the back lips; the sensor rests on the ledges |
| Vented back | open: only the 5 mm corner lips and the bar below the sensor; no wall across it |
| Gap at the plate | 5.4 mm from the plate face to the sensor's left side (`gap` + `clr`) |
| USB-C plug, 12 × 7 mm, both ways round (near the back and near the front) | no overlap, 1.9 mm clear of the ledges, passes out of the bottom |
| Screw holes (hole check) | 2 × Ø4.5 mm through, Ø9 mm 90° countersink, on the centre line at Z −11 and +95.4 (sensor from 0 to 87) |
| Screwdriver reach | a Ø9 mm rod from each hole straight out 80 mm in front of the plate touches nothing: the bottom one passes the Ø10 mm hole in the right wall, the top one passes 3.9 mm above the sensor |
| Thinnest wall | 1.75 mm, where the countersinks are; nothing under 1.5 mm |
| Overhangs at 45° (upright, +Z) | no faces flagged. The 4 lower parts of the round holes can't be measured by the check; the teardrops end them at their 45° tangent points |
| Rebuild | changing `pl_w` to 90 and `clr` to 0.6 rebuilds with no errors (box ±45 mm wide, 0.6 mm gaps on all four sides, holes follow), then set back |

The right wall is held by the bars under the sensor and the lips, not by a back wall, so it flexes a little when the holder is empty; with the sensor in, it is firm. If it feels too loose, make the bars under the sensor taller in the CAD file.

## Retired: back-mount holder (v1)

The first holder screwed the sensor's **back** to the 45 mm face of the beam. That is the face with all the vents, so it would have choked the particle sensor's fan and measured warmed, trapped air. Don't print it. Its files are kept in [enclosure/v1-back-mount/](enclosure/v1-back-mount/) (CAD, STEP, `holder.stl`, `fit-test.stl`) and its previews in [docs/v1-back-mount/](docs/v1-back-mount/), only as a reference for the ledge-and-lip style.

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
| `enclosure/` | The holder and its fit test: `vindstyrka-side-holder.solidcraft` (CAD), `.step`, `side-holder.stl`, `side-fit-test.stl` |
| `enclosure/v1-back-mount/` | The retired back-mount holder (don't print: it covers the vents) |
| `docs/` | Holder previews (`side-preview*.png`); `docs/v1-back-mount/` has the retired holder's |
