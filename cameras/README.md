# Cameras

Move the outside cameras from battery to wired, so they record all the time. The battery cameras wake on motion and start a second or two late, so someone who walks into the driveway and leaves again is often missed. In winter the solar panels don't keep up either: one camera was down to 16 %.

The plan is a UniFi Protect NVR Instant kit: the NVR with a 6-port PoE switch, four G5 Turret Ultra cameras and a 1 TB drive. Two of the wired cameras replace battery cameras, and two go where nothing looks today.

| Step | Status |
|---|---|
| Choose the kit (NVR Instant + 4 × G5 Turret Ultra, ~5,000 DKK) | Deciding |
| Check that the NVR runs behind the Deco mesh without a UniFi gateway | To do |
| Placement from the house model | Done ([placement.svg](docs/placement.svg)) |
| Drive: 4 TB surveillance drive instead of the 1 TB | To buy |
| Pull the cables, mount, adopt in Protect | To do |
| Home Assistant (UniFi Protect integration) and the floor plan | To do |

## Placement

![Camera placement](docs/placement.svg)

The plot is closed all round by hedges, a fence and the garage. There are only two ways in. People and cars enter from the street at the west end of the driveway. The arched gate between the house and the garage is the only way into the garden. The four wired cameras are placed around those two points.

| # | Where | Looks at | Replaces |
|---|---|---|---|
| 1 | Driveway side of the house, under the eave, about 1 m west of the front door | Back along the driveway to the entrance, about 11 m away. People coming in walk towards it, so it gets faces, and it sees them cross the whole west half of the driveway | New |
| 2 | House, north-east corner, next to the gate | Along the driveway: front door, utility door, the area in front of the garage door, and people walking up to the gate | The battery "Front door" camera |
| 3 | Gate wall, garden side | Through the gate into the yard, the office door, and down the path along the east side of the house towards the terrace | The battery "Front office" camera |
| 4 | Outer corner of the living room, at the terrace's garden end | The garden south and west of the living room, about 18 m deep | New |

These stay as they are: the video doorbell (battery), the camera in the apple tree (battery, the solar panel copes), and the two indoor cameras in the garage and the office.

Cable runs: 2 and 3 are both at the gate, a few metres from the garage, where the NVR goes. 1 runs along the driveway side of the house or through the loft, about 12 m. 4 goes through the loft to the living room corner, about 15–20 m. All are well inside the 100 m PoE limit.

For a fifth camera later (the NVR has 6 PoE ports), the west side of the house between the driveway and the garden is the only part with no view.

Camera 1 was first drawn on the house's north-west corner, aimed straight at the entrance. From there the opening to the street filled about 45 % of the picture, and it saw only about 30 % of the driveway. From beside the front door, looking back west, the street is about 30 % of the picture and the camera sees about 45 % of the driveway. People walking in face it, rather than passing it side-on. The entrance is further away (about 11 m, roughly 100 pixels per metre), which is enough to recognise someone you know. It's not enough to read a number plate, and that wasn't possible from the corner either (about 150 px/m at 7–8 m). Any camera that sees the entrance also sees the street through it, so draw a privacy mask over the street in Protect, so only our own plot is recorded.

Camera 4 was first drawn in the corner by the bedroom, under the terrace roof. From there the living room blocks everything to the west, and it saw only about a quarter of the garden. From the living room's outer corner it sees about half, and with camera 3 the two cover about 60 % of the garden. The cost is that no camera looks at the terrace itself or its glass door. To get there you either come down the east path (camera 3) or cross the garden (camera 4), so both ways in are still on video.

The views on the plan use the G5 Turret Ultra's 102° horizontal angle and stop at walls (line of sight). Trees and hedges are not counted as blocking. The length of each view is drawn shorter than the camera really sees, so the plan stays readable. Check each spot with a phone in wide-angle mode before drilling.

## Kit and storage

- NVR Instant: one 3.5" drive bay, 6 × GbE PoE (40 W in total, 15.4 W per port), 1 × GbE uplink, HDMI out. Up to 8 cameras at 2K.
- G5 Turret Ultra: 4 MP (2688 × 1512), 102° horizontal view, IR night vision to 30 m, PoE.
- Continuous recording at 2K uses about 150–180 GB a day for 4 cameras, roughly:
  - 1 TB: about 5–6 days
  - 4 TB: about 3 weeks
  - 8 TB: about 6 weeks
- Use a surveillance drive (WD Purple, Seagate SkyHawk); 5400 rpm is fine. 4 TB is the best value.

## Where things are

- `docs/placement.svg`: the plan. It is drawn from the house model by `docs/gen_plan.py`. To change a camera, edit `CAMS` in the script and run `python3 docs/gen_plan.py path/to/our-dk-home/data/home.json`.
- The house, plot, hedges and paths come from [our-dk-home](https://github.com/balexandre/our-dk-home) (`data/home.json`).

## Sources

- [NVR Instant tech specs](https://techspecs.ui.com/unifi/cameras-nvrs/unvr-instant), [NVR Instant Kit](https://techspecs.ui.com/unifi/cameras-nvrs/unvr-instant-kit), [Introducing UNVR Instant](https://blog.ui.com/article/introducing-unvr-instant)
- [G5 Turret Ultra tech specs](https://techspecs.ui.com/unifi/cameras-nvrs/uvc-g5-turret-ultra)
- [Dong Knows review](https://dongknows.com/ubiquiti-unvr-instant-review/) (works behind a third-party router)
