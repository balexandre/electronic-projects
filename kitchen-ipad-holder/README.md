# Kitchen iPad holder

A 3D-printed wall holder that keeps a first-generation iPad Air (A1474) in landscape on the side of a kitchen cabinet, charging and showing a Home Assistant dashboard. It has a ledge along the bottom and a dock block on the right with a Lightning plug fixed inside it. The iPad slides in from the left and seats on the plug. The cable runs hidden between the holder and the cabinet and leaves the right block downward, upward or straight out to the right, whichever you choose.

![front view with a stand-in iPad](docs/preview-front.png)

## Status

| Step | State |
|---|---|
| Design, parametric (SolidCraft) | ✅ Done, Dec 2026 |
| Port position and Apple plug sizes in the model | ✅ Confirmed |
| Print `quick-test-plug.stl` + `plug-key.stl`: plug, clip, lip, friction | 🟡 First print: the clip prongs snapped and the plug rotated, both fixed in the design. Reprint to check |
| Print `fit-test-right-end.stl` if the quick test needs changes | ⬜ Optional |
| Print `holder.stl` + `plug-key.stl`, mount on the cabinet | ⬜ |
| Smart plug to cycle charging (battery care) | ⬜ |

## Where things are

| File | What |
|---|---|
| [enclosure/quick-test-plug.stl](enclosure/quick-test-plug.stl) | **Print this first.** A 38 x 65 mm slice of the dock block around the plug, about 12 g. |
| [enclosure/fit-test-right-end.stl](enclosure/fit-test-right-end.stl) | The full-height right 64 mm, if you want to check the plug against the ledge too. |
| [enclosure/holder.stl](enclosure/holder.stl) | The full holder: 248 x 184.5 x 10.5 mm, about 115 g solid. |
| [enclosure/plug-key.stl](enclosure/plug-key.stl) | The plug clip: a rounded plate behind the plug and a keyhole fork that grips the cable. |
| [enclosure/ipad-air-holder.step](enclosure/ipad-air-holder.step) | Holder and plug clip, for Fusion, FreeCAD and other CAD tools. |
| [enclosure/ipad-air-holder.solidcraft](enclosure/ipad-air-holder.solidcraft) | The parametric source (parameters below). Use the bodies `Holder` and `PlugKey`. The `*_unmirrored` bodies are the source the final bodies are mirrored from. |

## How it holds the iPad

- **Weight.** The iPad weighs 469 g (4.6 N). The bottom ledge carries all of it, and the plug carries none.
- **Tipping forward.** A 5 mm lip along the ledge and a 4 mm lip on the right block cover the front border, not the screen. Once the iPad sits behind both lips, it can't rotate away from the wall. Without them, any tilt would lever the iPad on its Lightning port, which is how ports get damaged.
- **Sliding left.** This is the only way the iPad can move. The plug's own retention holds it, plus a little friction in the 8.1 mm slot (0.6 mm of play for a 7.5 mm iPad). Taps and swipes push into the wall, not sideways.

## How the plug is held

![back of the quick test: plug pocket, key and cable path](docs/preview-quick-test-back.png)

The pocket, the plug clip and the cable channel all open toward the wall. Once the holder is mounted, the cabinet side closes them.

### Plug clip

![plug clip on a stand-in plug and cable](docs/preview-plug-clip.png)

The clip (`plug-key.stl`) holds the plug at the right height, stops it rotating, and keeps itself in place by gripping the cable:

- **Plate:** 11.8 x 9.8 x 3.7 mm. Its front face has a rounded hollow that matches the back half of the plug body. The holder's pocket is rounded the same way for the front half. Together they wrap the plug's whole rounded outline with 0.15 mm of clearance (`pclr`), so the plug can't rotate but isn't a tight fit either. The plate is wider than the plug, and its edges sit on a step in the pocket, so it locates exactly.
- **Arm:** 4 mm wide. It runs along the wall side under the cable sleeve, through the sleeve slot.
- **Fork:** just past the sleeve, a solid 7.1 mm-wide block with a keyhole cut into it: a chamfered 2.3 mm mouth (`prong_gap`) leading into a 2.6 mm round seat (`seat_d`). The 2.7 mm cable squeezes through the mouth and springs back in the seat. The soft cable jacket gives, not the plastic. The fork can't slide toward the iPad, because it's wider than the sleeve slot.

![fork keyhole, seen end-on](docs/preview-fork-keyhole.png)

The first test print had two thin 1.2 mm prongs with nubs at their tips. They snapped after three fittings, because they printed flat and had to flex across the layer lines to let the cable past. The solid keyhole fork doesn't need to flex.

To fit it, put the plug in its pocket, then press the clip in from the back: plate behind the plug, keyhole over the cable. Push until the cable pops into the seat.

![plug wrapped by the rounded pocket and clip, seen from the iPad side](docs/preview-plug-fit-end.png)

| Load | What stops it |
|---|---|
| **Pushing the iPad onto the plug** (plug pushed right) | The rounded pocket narrows to a 5 mm slot for the cable sleeve. The back of the plug body bears on that step. |
| **Plug rotating** | The holder's rounded pocket and the clip's rounded plate match the plug's outline. |
| **Plug falling back out of the pocket** | The clip plate sits behind the plug, and the clip is held on by the cable. Once the holder is mounted, the cabinet wall closes the pocket too. |
| **Pulling the iPad out** (plug pulled left) | The cable is held in the fork's keyhole, and the fork bears against the end of the sleeve slot, so the cable and plug can't follow the iPad out. The bumps in the cable channel and, on the up and down routes, the 90° bend add to that. |
| **Cable tugged from outside** | The bumps grip the cable along the channel, so the plug doesn't feel the pull. |

## Cable routes

![back of the holder: down, up and side cable routes](docs/preview-cable-routes.png)

After the plug and its sleeve, the cable enters a 12 mm bend chamber. From there it can leave three ways, and you pick one when you fit it:

| Route | Where it comes out |
|---|---|
| **Down** | A channel to the bottom of the right block, toward a socket below. |
| **Up** | A channel to the top of the right block, for example into the cabinet above. |
| **Side** | Straight through to the right-hand face of the block, along the cabinet side. There's no bend on this route. |

All three channels are 3.0 mm wide for the 2.7 mm cable and have small bumps that stick out 0.3 mm (`bump`) from each wall. That narrows the gap to 2.4 mm. There's a pair every 12 mm on the up and down routes and one pair on the side exit. Press the cable in past the bumps and it stays in place on its own while you mount the holder. After that, the cabinet wall closes the channel. The two channels you don't use stay empty.

## Home button

![home button close-up](docs/preview-home-button.png)

In landscape, the home button sits in the middle of the right border, about 5–16 mm in from the edge. The right lip only covers the outer 4 mm, and it has a 26 mm notch around the button so your thumb has room.

## Parameters

Confirmed:

- **Port position:** centred on the edge, 84.75 mm from either side (`pz`), and 3.75 mm from the front and back faces (`port_y`, which is mid-thickness).
- **Plug body (genuine Apple):** `boot_w` 7.7 mm, `boot_l` 12 mm, `boot_t` 4.8 mm (the top of the 4.5–4.8 mm range).
- **Pocket and clip plate:** the plug sits in a rounded 8.0 x 5.1 mm slot, half in the holder and half in the clip plate. The plate sits in a 10 mm-wide recess behind it.
- **Cable (genuine Apple):** `cable_d` 2.7 mm. The channels are 3.0 mm, and the bumps narrow them to 2.4 mm. If the cable slides, raise `bump`. If it won't go in, lower `bump`.

Other settings:

- **`pclr`, 0.15 mm:** the clearance around the plug in the rounded slot. Lower it if the plug still wobbles, raise it if the plug won't go in.
- **`prong_gap`, `cable_d` - 0.4 mm (2.3 mm), and `seat_d`, `cable_d` - 0.1 mm (2.6 mm):** the fork's mouth and seat. Widen the mouth if the cable is too hard to push in.
- **`clr`, 0.6 mm:** the play between the iPad and the lip. Raise it if the iPad is tight in the slot.
- **`relief_w`, 5 mm:** the cable sleeve slot. Apple's sleeve is narrower, so 5 mm leaves room.
- **Speaker windows:** these sit on each side of the plug, 12 to 60 mm from the port centre. They're estimated. A 1.5 mm bridge keeps the lip attached to the block in front of them.

## Quick test

1. Print `quick-test-plug.stl` face-down and `plug-key.stl` flat (see Printing). It takes about half an hour.
2. Push the plug into its pocket from the back, with its face flush with the inner end wall. Lay the sleeve in its slot, then press the cable into the route you want to test (down, up or side) past its bumps. The test piece includes the start of all three routes, each with bumps. Press the clip in behind the plug until the cable pops into the fork's seat.
3. Lay the test piece back-down on a table. The table stands in for the cabinet wall. Lay the iPad screen-up on the same table and slide its right edge under the lip onto the plug.
4. Check these:
   - The plug enters the port without forcing, and the iPad edge ends flush against the block.
   - The iPad slides with light friction, not loose and not stuck.
   - The plug sits still: no rotation, and its face flush with the end wall.
   - The plug stays in the pocket when you pull the iPad off.
   - The clip stays on when you turn the piece over, and comes off and goes back on again without breaking.
   - The home button is free.

The test can't check the plug height above the ledge. That comes from the iPad's 169.5 mm height, and `fit-test-right-end.stl` checks it if you want to be sure.

## Printing (Bambu X2D)

- **Orientation:** front face down. Use "Lay on face" and pick the face with the countersinks. That way there are no overhangs, the pocket and channels are open on top, and the visible face gets the plate texture.
- **No supports.**
- **Single nozzle:** the full holder is 248 mm long, which fits the 256 mm single-nozzle bed but not the 235.5 mm dual-nozzle width.
- **Material:** PETG or ASA. PLA works away from the oven, but a charging iPad gets warm.
- **Settings:** 0.2 mm layers and 3–4 walls.
  - **Infill:** 15 % gyroid for the holder. Its load is small: 4.6 N on the ledge. For the test prints, 10 % is plenty.
  - **Why infill doesn't matter for fit:** the pocket, bumps and lips are all thin features that the slicer prints as walls, so infill doesn't change them.
  - **Plug clip:** print it flat, with its back (the side that faces the wall) on the bed, and the rounded hollow and keyhole facing up. It needs no supports and prints solid anyway.

## Install

1. Fit the plug, cable and clip as in the quick test.
2. Use a level, then mount the holder with five 3.5 mm countersunk wood screws, about 20 mm long. Check the panel thickness first so the screws don't come out inside the cabinet. Or use foam mounting tape, keeping it off the pocket and channel.
3. Rest the iPad on the ledge behind the lip, toward the left, and slide it right onto the plug.

## Battery care

A 2013 battery held at 100 % all day for years tends to swell. Put the charger on a smart plug and let Home Assistant cycle it, for example on for 2 hours and off for 4. That keeps the battery mid-range. If it swells, the lips will be the first thing it presses against.
