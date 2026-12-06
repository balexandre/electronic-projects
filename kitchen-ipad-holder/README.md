# Kitchen iPad holder

A 3D-printed wall holder that keeps a first-generation iPad Air (A1474) in landscape on the side of a kitchen cabinet, charging and showing a Home Assistant dashboard. It has a ledge along the bottom and a dock block on the right with a Lightning plug fixed inside it. The iPad slides in from the left and seats on the plug. The cable runs hidden between the holder and the cabinet and leaves the right block downward, upward or straight out to the right, whichever you choose.

It mounts without visible screws: a thin L-shaped plate is screwed to the cabinet, and the holder slides down over it and clicks into place. From the front and the edges you only see the holder.

![front view with a stand-in iPad](docs/preview-front.png)

## Status

| Step | State |
|---|---|
| Design, parametric (SolidCraft) | ✅ Done, Dec 2026 |
| Port position and Apple plug sizes in the model | ✅ Confirmed |
| Print `quick-test-plug.stl` + `plug-key.stl`: plug, clip, lip, friction | 🟡 First print: the clip prongs snapped and the plug rotated, both fixed in the design. Reprint to check |
| Print `fit-test-right-end.stl` if the quick test needs changes | ⬜ Optional |
| v2: hidden mount (no screw holes, no speaker windows) | ✅ Designed, Dec 2026 |
| Print `mount-test-holder.stl` + `mount-test-plate.stl`: slide, hooks, click | ⬜ |
| Print `holder.stl` + `plug-key.stl` + `mount-plate.stl`, mount on the cabinet | ⬜ |
| Smart plug to cycle charging (battery care) | ⬜ |

## Where things are

| File | What |
|---|---|
| [enclosure/quick-test-plug.stl](enclosure/quick-test-plug.stl) | **Print this first.** A 38 x 65 mm slice of the dock block around the plug, about 12 g. |
| [enclosure/fit-test-right-end.stl](enclosure/fit-test-right-end.stl) | The full-height right 64 mm, if you want to check the plug against the ledge too. |
| [enclosure/mount-test-holder.stl](enclosure/mount-test-holder.stl) + [mount-test-plate.stl](enclosure/mount-test-plate.stl) | The dock end of the holder (64 x 88 mm) and of the plate, to try the slide, the hooks and the click before printing the big parts. |
| [enclosure/holder.stl](enclosure/holder.stl) | The full holder: 248 x 184.5 x 10.5 mm, about 105 g solid. |
| [enclosure/mount-plate.stl](enclosure/mount-plate.stl) | The hidden mounting plate: 222.6 x 80.6 x 3 mm, about 11 g, five countersunk screw holes. |
| [enclosure/plug-key.stl](enclosure/plug-key.stl) | The plug clip: a rounded plate behind the plug and a keyhole fork that grips the cable. |
| [enclosure/mount-plate-complete.3mf](enclosure/mount-plate-complete.3mf) | Bambu Studio project (X2D, textured PEI plate) with the holder, mounting plate and plug clip laid out on one plate. |
| [enclosure/ipad-air-holder.step](enclosure/ipad-air-holder.step) | Holder, plug clip and mounting plate, for Fusion, FreeCAD and other CAD tools. |
| [enclosure/ipad-air-holder.solidcraft](enclosure/ipad-air-holder.solidcraft) | The parametric source (parameters below). Use the bodies `Holder`, `PlugKey` and `MountPlate`. The `*_unmirrored` bodies are the source the final bodies are mirrored from. |
| [enclosure/v1-screws/](enclosure/v1-screws/) | Version 1, screwed through the front, with speaker windows. Kept for reference. |

## How it holds the iPad

- **Weight.** The iPad weighs 469 g (4.6 N). The bottom ledge carries all of it, and the plug carries none.
- **Tipping forward.** A 5 mm lip along the ledge and a 4 mm lip on the right block cover the front border, not the screen. Once the iPad sits behind both lips, it can't rotate away from the wall. Without them, any tilt would lever the iPad on its Lightning port, which is how ports get damaged.
- **Sliding left.** This is the only way the iPad can move. The plug's own retention holds it, plus a little friction in the 8.1 mm slot (0.6 mm of play for a 7.5 mm iPad). Taps and swipes push into the wall, not sideways.

## Hidden mount

![back of the holder, without and with the mounting plate](docs/preview-mount-back.png)

The holder's back has an L-shaped recess, 3.2 mm deep, along the bottom rail and up the dock block. The mounting plate fits in it with 0.2 mm of clearance, so the holder's back still sits flat on the cabinet, the iPad stays where it was and the plug pocket and cable channels are still closed by the wall. The recess is closed on every side, so the plate can't be seen from the front, the edges or below.

![mounting plate, front](docs/preview-mount-plate.png)

**Hooks.** The top edges of the plate's bar and arm are bevelled at 45°, toward the wall. Above each one the holder has a matching lip, 1.5 mm deep, that drops into the wedge between the bevel and the wall. It's a small French cleat: the weight pulls the holder down, and the bevel pulls it against the wall.

![rail section: holder 2.2 mm high before sliding down (left), seated (right); the brown strip is the cabinet](docs/preview-mount-hook.png)

**Slide.** You put the holder against the cabinet 2.2 mm higher than its final place, with the lips just above the plate, then slide it straight down. In the model, nothing touches along that path except the latch.

**Latch.** On the arm's outer edge, a 3 mm-wide, 16 mm-long finger has a 0.6 mm bump with 45° ramps. While you slide the holder down, the recess wall pushes the bump in by 0.4 mm. At the bottom it clicks into a notch in the holder. The finger bends sideways, in the plane of the plate, so it flexes along its layers rather than across them, which is what broke the thin prongs on the first plug clip. Pushing the bump in takes about 4 N, so lifting the holder off takes a firm push upward (about 1 kg of force) and a knock won't do it.

![latch: the plate's finger with its bump in the holder's notch, seen from the wall side](docs/preview-mount-latch.png)

| Load | What holds it |
|---|---|
| Weight, about 5.7 N for the iPad and holder | Both lips sit on both bevels, 222 + 20 mm of bearing. |
| The iPad's weight sits in front of the wall, so the top of the holder wants to tip outward | The arm hook, about 70 mm up, takes it. That's under 0.5 N. |
| Sliding the iPad in and out, a sideways push | The plate fits the recess with 0.2 mm of play at both ends, and the hooks don't care about sideways loads. |
| Someone lifting the holder | The latch. |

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
- **Mount:** plate 3 mm thick, 0.2 mm clearance in the recess all round, 2.2 mm slide, hooks 1.5 mm at 45°, latch bump 0.6 mm with 0.4 mm of it pressed in. These are plain numbers in the features after `ForkLeadIn` (`RailRecess` to `LatchNotch` on the holder, `PlateBar` to `PlateHole5` on the plate), not parameters. If the click is too stiff or too soft, change `LatchBump`'s length and the plate's `LatchSlotSide`.
- **No speaker windows:** v1 had windows on each side of the plug. As a dashboard the iPad doesn't need its speakers, so v2 leaves the block solid.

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

### Mount test

Print `mount-test-holder.stl` (front face down) and `mount-test-plate.stl` (back down), about an hour together. Lay the plate back-down on the table, put the holder piece on it about 2 mm toward the plate's top, press it flat and slide it down. Check these:

- It goes flat onto the plate with a light push, and slides down without catching.
- It clicks at the bottom, and then doesn't lift off the table when you pick the pair up by the holder piece.
- Pushed up firmly, it unclicks and comes off.

If the click is too stiff or too soft, change the bump (see Parameters).

## Printing (Bambu X2D)

- **Orientation, holder:** front face down. Use "Lay on face" and pick the front face (the lips' faces are in the same plane). That way the pocket, channels and mount recess are open on top, the visible face gets the plate texture, and the only overhangs are the hook lips' 45° bevels.
- **Orientation, plate:** back (the flat wall side) down, countersinks up. The hook bevels end up at the bed edge, which prints fine. It's 222.6 mm long, so it also fits the dual-nozzle width.
- **No supports.**
- **Single nozzle:** the full holder is 248 mm long, which fits the 256 mm single-nozzle bed but not the 235.5 mm dual-nozzle width.
- **Material:** PETG or ASA. PLA works away from the oven, but a charging iPad gets warm.
- **Settings:** 0.2 mm layers and 3–4 walls.
  - **Infill:** 15 % gyroid for the holder. Its load is small: 4.6 N on the ledge. For the test prints, 10 % is plenty.
  - **Why infill doesn't matter for fit:** the pocket, bumps and lips are all thin features that the slicer prints as walls, so infill doesn't change them.
  - **Mounting plate:** 4 walls. At 3 mm thick it prints almost solid whatever the infill.
  - **Plug clip:** print it flat, with its back (the side that faces the wall) on the bed, and the rounded hollow and keyhole facing up. It needs no supports and prints solid anyway.

## Install

1. **Mark the spot.** Seat the plate in the holder's recess, hold the pair where you want it, level it, and draw a pencil line along the holder's bottom edge and its dock-end edge. When seated, the plate sits 3.4 mm above the holder's bottom edge and 12 mm in from its dock end. The holder also reaches 14 mm past the plate's other end and 100.5 mm above the arm.
2. **Screw the plate.** Place it on those offsets, level it along the 222 mm bar, and fix it with five 3.0 mm countersunk wood screws. Choose the length so they stay inside the panel: the plate is 3 mm, so on a 16 mm cabinet side use 3.0 x 12 mm. The heads must sit flush or below, or the holder won't slide over them.
3. **Fit the plug, cable and clip** in the holder as in the quick test, with the cable in the route you want.
4. **Hang the holder.** Hold it against the cabinet about 2 mm above its final place, with the recess over the plate, press it flat and slide it down until it clicks.
5. **Slide the iPad in.** Rest it on the ledge behind the lip, toward the left, and slide it right onto the plug.

To take the holder off, remove the iPad, push the holder firmly straight up until it unclicks, then pull it away from the wall.

## Version 1 (screws)

The first version, in [enclosure/v1-screws/](enclosure/v1-screws/), had no plate. It was screwed through its front with five 3.5 mm countersunk screws, and had speaker windows on each side of the plug. The plug pocket, plug clip (`plug-key.stl`, same file for both) and cable routes are the same in both versions.

## Battery care

A 2013 battery held at 100 % all day for years tends to swell. Put the charger on a smart plug and let Home Assistant cycle it, for example on for 2 hours and off for 4. That keeps the battery mid-range. If it swells, the lips will be the first thing it presses against.
