# Enclosure (3D printed)

Design it **after** the board and battery are in hand: measure with calipers and use Waveshare's outline drawing (wiki → Resources). Put CAD files and STLs in `enclosure/`.

## Parts

1. **Body**: holds the board, battery compartment, sensors.
2. **Front bezel**: holds the glass by its edge. Optional: rotating ring with a magnet for the AS5600.
3. **Magnetic back**: 8×3 mm N52 magnets (6 per device; or 4 × 10×3) in pockets, plus the device half of the pogo connector. See [Magnets](#magnets).
4. **Bases** (swappable, all accept the magnetic back):
   - **Cabinet plate** (planned main spot: side of a kitchen cabinet): thin printed plate with its own magnets, attached with **3M VHB / Command strips** (no holes) or 2–3 small wood screws. Optional 15–30° wedge so the screen faces where you stand. Pogo half + USB-C breakout; cable runs down the cabinet edge to a socket. Mount at ~150–160 cm, away from kettle/oven/dishwasher steam.
   - **Wall plate**: keyhole slots for a screw, a channel for the USB cable leaving from the bottom, pogo half + USB-C breakout.
   - **Table stand**: 15–20° tilt, weighted foot (a few large washers inside), USB-C at the back, pogo half.
   - **Fridge / any steel surface**: no base, the magnets hold directly. No charging.

## Rules for a kitchen

- **PETG or ASA**, not PLA. Keep it away from the stove, the oven and the kettle.
- **Hold the screen by the glass edge** with a printed lip and thin foam. Never press on the back of the LCD (it causes blotches).
- **M2 heat-set inserts** for every screw.
- **Battery in its own compartment**, away from the warm parts, ~1 mm space around it, foam tape only.
- **Vents** at the bottom and the top; the backlight and the ESP32-S3 get warm.
- **Keep the Wi-Fi antenna clear**: no magnets, screws, metal-filled or "silk" filament close to the ESP32 module's antenna end.
- **BH1750**: needs a 3–4 mm hole or a clear plug in the front or top.
- **LD2410C**: can stay inside; mmWave goes through plastic. Point it towards the room, not the wall.
- Print the front **face down on a textured PEI plate** for a clean finish. Smooth surfaces are easier to wipe than grilles.
- Magnets in a pattern that **only fits one way**, so the pogo `+` and `−` can't be swapped.

## Measurements to collect

| What | Value |
|---|---|
| Board + glass diameter | |
| Glass thickness / total thickness | |
| Position of USB-C, buttons, SH1.0 sockets, MX1.25 socket, TF slot | |
| Antenna position | |
| Battery (measured, with plug) | 50×34×10 mm nominal |

## Magnets

- **8×3 mm N52**: about 1.5–2 kg pull each straight onto steel. Hanging on a wall or fridge, the device is held by friction, only ~20–30 % of that, so use **6** per device. The device weighs ~150–200 g.
- **Open pockets glued from the back** (simplest, strongest): pocket = magnet + 0.1–0.15 mm, a drop of CA glue or epoxy, pressed in flush after printing.
- **Hidden (pause at height)**: pocket depth = magnet + 2 layers, so the magnet sits **0.2–0.4 mm below** the layer the nozzle prints next. Glue them in at the pause, then resume. The cover layers cost ~30 % of the holding force.
- **The nozzle won't pull them**: brass nozzles and aluminium/copper heater blocks are not magnetic. A **hardened-steel nozzle**, steel screws or an inductive probe on the print head can lift a loose magnet, so glue them and keep them below the top surface.
- **Heat**: N-grade magnets weaken above ~80 °C. A PETG bed at 70–80 °C is borderline for magnets in the first few mm. Put the pockets higher in the part, or glue them in after printing.
- **The steel PEI sheet on a magnetic bed** pulls on magnets placed in the first layers; another reason to put them higher up or add them afterwards.
- **Polarity**: mark one face of every magnet with a pen before inserting. All device magnets face the same way; the mount's magnets face the opposite way, so they attract. Use a pattern that only fits one way round, so the pogo `+`/`−` can't be swapped.
