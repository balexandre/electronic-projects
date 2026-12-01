# Enclosure (3D printed)

Design it **after** the board and battery are in hand: measure with calipers and use Waveshare's outline drawing (wiki → Resources). Put CAD files and STLs in `enclosure/`.

## Parts

1. **Body**: holds the board, battery compartment, sensors.
2. **Front bezel**: holds the glass by its edge. Optional: rotating ring with a magnet for the AS5600.
3. **Magnetic back**: 10×3 mm magnets pressed into pockets, plus the device half of the pogo connector.
4. **Bases** (swappable, all accept the magnetic back):
   - **Wall plate**: keyhole slots for a screw, a channel for the USB cable leaving from the bottom, pogo half + USB-C breakout.
   - **Table stand**: 15–20° tilt, weighted foot (a few large washers inside), USB-C at the back, pogo half.
   - **Fridge**: no base, the magnets hold directly. No charging.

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
