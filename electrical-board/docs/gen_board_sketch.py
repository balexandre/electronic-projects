"""Generate board-sketch.svg: front view of the planned board.

The supply cables from the distribution box below are short, so the main switch
and surge protection sit on the bottom row, fed from below, and feeders run up
the right-hand gutter to the comb busbars of the rows above.

Scale: 2 px per mm. Board front 260 x 460 mm -> 520 x 920 px, legend panel to the right.
Usage: python gen_board_sketch.py <output.svg>
"""
import sys

PX = 2            # px per mm
MOD = 18 * PX     # one DIN module
BOARD_W, BOARD_H = 260 * PX, 460 * PX
X0 = (BOARD_W - 12 * MOD) // 2   # left edge of the 12-module rows
DEV_H = 170       # device height (85 mm)
ROW_TOP = [120, 390, 660]

C = {"L1": "#8B4513", "L2": "#222222", "L3": "#888888", "N": "#1E6FD9", "PE": "#3A9A3A"}
PHASES = ["L1", "L2", "L3", "N"]

# Rows top to bottom: (modules, title, subtitle, kind)
ROWS = [
    [(1, "B10", "Lights", "rcbo"),
     (1, "B10", "Lights", "rcbo"),
     (1, "B10", "Kitchen", "rcbo"),
     (1, "B10", "Disp", "rcbo"),
     (1, "B13", "Sockets", "rcbo"),
     (1, "B13", "Sockets", "rcbo"),
     (1, "B13", "Living", "rcbo"),
     (1, "", "spare", "blank"),
     (1, "", "spare", "blank"),
     (1, "", "spare", "blank"),
     (1, "", "spare", "blank"),
     (1, "", "spare", "blank")],
    [(5, "Stove RCBO", "R9D54716 3P+N B16", "rcbo3"),
     (4, "Heat pump", "Legrand C32 (kept)", "mcb3"),
     (1, "B16", "Washer", "rcbo"),
     (1, "B16", "Dishw.", "rcbo"),
     (1, "B10", "Gas pump", "rcbo")],
    [(1, "B13", "Sockets", "rcbo"),
     (1, "B13", "Sockets", "rcbo"),
     (1, "B13", "Sockets", "rcbo"),
     (5, "Surge protection", "A9L16297 3P+N", "spd"),
     (4, "Main switch", "A9S65463 4P 63A", "main")],
]
COMBS = {0: (0, 7), 1: (2, 5), 2: (0, 3)}   # row -> first and last+1 module index covered

out = []
def add(s): out.append(s)

def text(x, y, s, size=11, anchor="middle", weight="normal", fill="#222", rotate=None):
    tr = f' transform="rotate({rotate} {x} {y})"' if rotate is not None else ""
    add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{tr}>{s}</text>')

def line(pts, color, w=3, dash=None):
    d = " ".join(f"{x},{y}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{da}/>')

W = BOARD_W + 330
H = BOARD_H + 50
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Helvetica, Arial, sans-serif">')
add(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')

# enclosure
add(f'<rect x="4" y="20" width="{BOARD_W - 8}" height="{BOARD_H - 8}" rx="10" fill="#f1efe9" stroke="#999" stroke-width="3"/>')
text(BOARD_W / 2, 14, "Front 260 × 460 mm · 3 rows × 12 modules", 12, weight="bold")

# DIN rails
for top in ROW_TOP:
    y = top + DEV_H / 2
    add(f'<rect x="{X0 - 14}" y="{y - 9}" width="{12 * MOD + 28}" height="18" fill="#c9c9c9" stroke="#aaa"/>')

# outgoing cables first, so devices and bars draw over them
pos = {}
for r, row in enumerate(ROWS):
    x = X0
    for i, (m, t, sub, kind) in enumerate(row):
        pos[(r, i)] = (x, m * MOD, ROW_TOP[r])
        x += m * MOD
for r, row in enumerate(ROWS):
    for i, (m, t, sub, kind) in enumerate(row):
        if kind in ("blank", "spd", "main"):
            continue
        x, w, top = pos[(r, i)]
        cx = x + w / 2
        y0 = top + DEV_H - 10
        line([(cx, y0), (cx, y0 + 28)], "#666", 2.5, "5 3")

# devices
for r, row in enumerate(ROWS):
    for i, (m, t, sub, kind) in enumerate(row):
        x, w, top = pos[(r, i)]
        if kind == "blank":
            add(f'<rect x="{x + 1}" y="{top + 45}" width="{w - 2}" height="{DEV_H - 90}" fill="#e4e2dc" stroke="#bbb" stroke-dasharray="4 3"/>')
            text(x + w / 2 + 4, top + DEV_H / 2, sub, 10, fill="#999", rotate=-90)
            continue
        fill = {"spd": "#fff7e0", "main": "#ffffff", "mcb3": "#f7f7f7"}.get(kind, "#ffffff")
        add(f'<rect x="{x + 1}" y="{top}" width="{w - 2}" height="{DEV_H}" rx="4" fill="{fill}" stroke="#555" stroke-width="1.5"/>')
        for ty in (top + 10, top + DEV_H - 10):
            n = m if m > 1 else 2
            for k in range(n):
                add(f'<circle cx="{x + (k + 0.5) * w / n}" cy="{ty}" r="4" fill="#ccc" stroke="#777"/>')
        tw = 26 if m == 1 else w - 20
        add(f'<rect x="{x + (w - tw) / 2}" y="{top + 100}" width="{tw}" height="34" rx="3" fill="#333"/>')
        if kind in ("rcbo", "rcbo3"):
            add(f'<rect x="{x + w / 2 - 6}" y="{top + 140}" width="12" height="8" rx="2" fill="#2e9e4f"/>')
        if m == 1:
            a, b = COMBS[r]
            if kind == "rcbo" and a <= i < b:
                ph = PHASES[(i - a) % 3]
                add(f'<rect x="{x + 5}" y="{top + 17}" width="{w - 10}" height="13" rx="3" fill="{C[ph]}"/>')
                text(x + w / 2, top + 27, ph, 9, weight="bold", fill="#fff")
            text(x + w / 2, top + 44, t, 11, weight="bold")
            text(x + w / 2 + 4, top + 94, sub, 10, rotate=-90, anchor="start")
        else:
            text(x + w / 2, top + 40, t, 12, weight="bold")
            text(x + w / 2, top + 58, sub, 10, fill="#444")
            extra = {"spd": "type 2, 20 kA", "rcbo3": "type A, 30 mA",
                     "main": "hovedafbryder", "mcb3": "→ attic sub-board"}[kind]
            text(x + w / 2, top + 76, extra, 10, fill="#444")

# comb busbars on the top terminals
def comb_y(r, k):
    """y of conductor k (L1, L2, L3, N) in row r's comb busbar."""
    return ROW_TOP[r] - 34 + k * 6

def comb_feed_x(r, k):
    """x where the feeder for conductor k drops onto row r's comb (just past its right end)."""
    a, b = COMBS[r]
    return pos[(r, b - 1)][0] + pos[(r, b - 1)][1] + 4 + k * 4

# comb busbars: four conductors (L1, L2, L3, N) above the row; each 1P+N RCBO takes
# its L from one phase conductor (cycling L1 -> L2 -> L3) and its N from the N conductor
for r, (a, b) in COMBS.items():
    top = ROW_TOP[r]
    xs = pos[(r, a)][0]
    xe = pos[(r, b - 1)][0] + pos[(r, b - 1)][1]
    add(f'<rect x="{xs + 1}" y="{top - 40}" width="{xe - xs - 2}" height="30" rx="4" fill="#f6e7c4" stroke="#d9a441" stroke-width="1.5"/>')
    for k, ph in enumerate(PHASES):
        line([(xs + 4, comb_y(r, k)), (comb_feed_x(r, k), comb_y(r, k))], C[ph], 2.5)
    for i in range(a, b):
        x, w, _ = pos[(r, i)]
        ph = PHASES[(i - a) % 3]
        k = PHASES.index(ph)
        lx, nx = x + w / 4, x + 3 * w / 4
        line([(lx, comb_y(r, k)), (lx, top + 10)], C[ph], 3)
        add(f'<circle cx="{lx}" cy="{comb_y(r, k)}" r="3" fill="{C[ph]}"/>')
        line([(nx, comb_y(r, 3)), (nx, top + 10)], C["N"], 3)
        add(f'<circle cx="{nx}" cy="{comb_y(r, 3)}" r="3" fill="{C["N"]}"/>')
    label = "comb busbar: L1 · L2 · L3 · N" if r == 0 else "comb"
    text(xs + 2, top - 44, label, 10, fill="#7a5512", anchor="start", weight="bold")

mx, mw, mtop = pos[(2, 4)]   # main switch, bottom row, right
sx, sw, stop = pos[(2, 3)]   # surge protection, left of it

# supply in: from the distribution box below, short, straight into the main switch bottom
for k, ph in enumerate(PHASES):
    tx = mx + (k + 0.5) * mw / 4
    line([(tx, BOARD_H + 22), (tx, mtop + DEV_H - 10)], C[ph], 4.5)
add(f'<rect x="{mx - 6}" y="{BOARD_H + 22}" width="{mw + 12}" height="14" rx="3" fill="#ddd" stroke="#999"/>')
text(mx + mw / 2, BOARD_H + 48, "supply in (short, from the distribution box)", 11, weight="bold", anchor="end")

# main switch top -> one feeder per conductor: SPD, row 3 comb, and up the right gutter
for k, ph in enumerate(PHASES):
    fx = mx + (k + 0.5) * mw / 4
    yy = ROW_TOP[2] - 50 - k * 6
    gx = BOARD_W - 24 + k * 4
    y2 = ROW_TOP[1] - 66 + k * 5
    y1 = ROW_TOP[0] - 66 + k * 5
    line([(fx, mtop + 10), (fx, yy)], C[ph], 3)
    # SPD tap
    tx = sx + (k + 0.5) * sw / 5
    line([(tx, yy), (tx, stop + 10)], C[ph], 2)
    # row 3 comb (left) and the gutter (right) on the same line
    c3 = comb_feed_x(2, k)
    line([(c3, yy), (gx, yy)], C[ph], 2.5)
    line([(c3, yy), (c3, comb_y(2, k))], C[ph], 2.5)
    # up the right gutter
    line([(gx, yy), (gx, y1)], C[ph], 2.5)
    # row 2: stove, heat pump, comb
    stx, stw, _ = pos[(1, 0)]
    hx, hw, _ = pos[(1, 1)]
    sxk = stx + (k + 0.5) * stw / 5
    line([(sxk, y2), (gx, y2)], C[ph], 2)
    line([(sxk, y2), (sxk, ROW_TOP[1] + 10)], C[ph], 2)
    if ph != "N":
        hxk = hx + (k + 0.5) * hw / 4
        line([(hxk, y2), (hxk, ROW_TOP[1] + 10)], C[ph], 2)
    c2 = comb_feed_x(1, k)
    line([(c2, y2), (c2, comb_y(1, k))], C[ph], 2.5)
    # row 1 comb, fed at its right end
    c1 = comb_feed_x(0, k)
    line([(c1, y1), (gx, y1)], C[ph], 2)
    line([(c1, y1), (c1, comb_y(0, k))], C[ph], 2.5)

# PE and N bars at the bottom left, below row 3's RCBOs
by = BOARD_H - 58
add(f'<rect x="{X0}" y="{by}" width="{3 * MOD + 40}" height="14" rx="3" fill="{C["PE"]}"/>')
text(X0 + (3 * MOD + 40) / 2, by + 28, "PE (earth) bar", 10, fill=C["PE"], weight="bold")
add(f'<rect x="{X0 + 3 * MOD + 50}" y="{by}" width="{2 * MOD + 10}" height="14" rx="3" fill="{C["N"]}" opacity="0.85"/>')
text(X0 + 3 * MOD + 50 + MOD + 5, by + 28, "N bar", 10, fill=C["N"], weight="bold")
# SPD earth -> PE bar
spe_x = sx + 4.5 * sw / 5
line([(spe_x, stop + DEV_H - 10), (spe_x, by - 14), (X0 + 3 * MOD + 30, by - 14), (X0 + 3 * MOD + 30, by)], C["PE"], 3)
# supply earth -> PE bar
line([(mx - 14, BOARD_H + 22), (mx - 14, BOARD_H - 22), (X0 + 20, BOARD_H - 22), (X0 + 20, by + 14)], C["PE"], 4)


# legend
LX = BOARD_W + 20
y = 40
text(LX, y, "Planned board (suggestive sketch)", 16, anchor="start", weight="bold"); y += 22
for s in ["Not a wiring diagram: the installer",
          "(autoriseret elinstallatør) decides the",
          "final layout, cable sizes and phases."]:
    text(LX, y, s, 11, anchor="start", fill="#555"); y += 16
y += 14
text(LX, y, "Rows", 13, anchor="start", weight="bold"); y += 20
for s in ["1  Lights, kitchen, Disp, socket RCBOs",
          "    (1 module each), 5 spare",
          "2  Stove (3P+N RCBO), heat pump C32 (kept),",
          "    washer, dishwasher, gas boiler pump",
          "3  3 socket RCBOs, surge protection,",
          "    main switch (fed from below)"]:
    text(LX, y, s, 11, anchor="start"); y += 16
y += 14
text(LX, y, "Why the main switch is at the bottom", 13, anchor="start", weight="bold"); y += 18
for s in ["The supply cables from the sealed",
          "distribution box below are short and only",
          "reach the bottom of the board. Lengthening",
          "them means opening that box."]:
    text(LX, y, s, 11, anchor="start"); y += 16
y += 14
text(LX, y, "Wires", 13, anchor="start", weight="bold"); y += 18
for ph, name in [("L1", "L1 brown"), ("L2", "L2 black"), ("L3", "L3 grey"), ("N", "N blue"), ("PE", "PE green/yellow")]:
    line([(LX, y - 4), (LX + 30, y - 4)], C[ph], 4)
    text(LX + 40, y, name, 11, anchor="start"); y += 18
line([(LX, y - 4), (LX + 30, y - 4)], "#666", 2.5, "5 3")
text(LX + 40, y, "outgoing circuit cable", 11, anchor="start"); y += 18
add(f'<rect x="{LX}" y="{y - 14}" width="30" height="16" rx="3" fill="#f6e7c4" stroke="#d9a441"/>')
text(LX + 40, y, "comb busbar: one copper bar, four conductors", 11, anchor="start"); y += 16
text(LX + 40, y, "each RCBO: L from one phase, N from N", 11, anchor="start", fill="#555"); y += 18
add(f'<rect x="{LX}" y="{y - 11}" width="30" height="13" rx="3" fill="{C["L2"]}"/>')
text(LX + 15, y - 1, "L2", 9, weight="bold", fill="#fff")
text(LX + 40, y, "phase of the RCBO (comb: L1 → L2 → L3 …)", 11, anchor="start"); y += 30
text(LX, y, "Flow", 13, anchor="start", weight="bold"); y += 18
for s in ["supply (below) → main switch",
          "main switch → surge protection",
          "main switch → right gutter → stove RCBO,",
          "    heat pump C32, comb busbars → RCBOs",
          "RCBO → its own circuit (L + N),",
          "earth of every circuit → PE bar"]:
    text(LX, y, s, 11, anchor="start"); y += 16
y += 14
text(LX, y, "Space", 13, anchor="start", weight="bold"); y += 18
for s in ["~31 of 36 modules used, 5 spare",
          "13 × R9DX RCBO (18 mm, B curve, type A,",
          "30 mA); which RCBO feeds what comes",
          "from the circuit map"]:
    text(LX, y, s, 11, anchor="start"); y += 16

add("</svg>")
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out))
