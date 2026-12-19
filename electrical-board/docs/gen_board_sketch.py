"""Generate electrical-board/docs/board-sketch.svg: front view of the planned board.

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

# (modules, title, subtitle, kind, circuit label)
ROWS = [
    [(4, "Main switch", "A9S65463 4P 63A", "main", ""),
     (5, "Surge protection", "A9L16297 3P+N", "spd", ""),
     (3, "", "spare", "blank", "")],
    [(5, "Stove RCBO", "R9D54716 3P+N B16", "rcbo3", "1"),
     (4, "Heat pump", "Legrand C32 (kept)", "mcb3", "5"),
     (1, "B16", "Washer", "rcbo", ""),
     (1, "B16", "Dishw.", "rcbo", ""),
     (1, "B10", "Gas pump", "rcbo", ""),
     (1, "B10", "spare", "blank", "")],
    [(1, "B10", "Lights", "rcbo", ""),
     (1, "B10", "Lights", "rcbo", ""),
     (1, "B10", "Kitchen", "rcbo", ""),
     (1, "B10", "Disp", "rcbo", ""),
     (1, "B13", "Sockets", "rcbo", ""),
     (1, "B13", "Sockets", "rcbo", ""),
     (1, "B13", "Sockets", "rcbo", ""),
     (1, "B13", "Living", "rcbo", ""),
     (1, "B13", "Sockets", "rcbo", ""),
     (1, "B13", "Sockets", "rcbo", ""),
     (1, "", "spare", "blank", ""),
     (1, "", "spare", "blank", "")],
]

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
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {BOARD_H + 40}" width="{W}" height="{BOARD_H + 40}" font-family="Segoe UI, Helvetica, Arial, sans-serif">')
add(f'<rect x="0" y="0" width="{W}" height="{BOARD_H + 40}" fill="#ffffff"/>')

# enclosure
add(f'<rect x="4" y="20" width="{BOARD_W - 8}" height="{BOARD_H - 8}" rx="10" fill="#f1efe9" stroke="#999" stroke-width="3"/>')
text(BOARD_W / 2, 14, "Front 260 × 460 mm · 3 rows × 12 modules", 12, weight="bold")

# DIN rails
for top in ROW_TOP:
    y = top + DEV_H / 2
    add(f'<rect x="{X0 - 14}" y="{y - 9}" width="{12 * MOD + 28}" height="18" fill="#c9c9c9" stroke="#aaa"/>')

# devices
pos = {}   # (row, idx) -> (x, w, top)
for r, row in enumerate(ROWS):
    x = X0
    top = ROW_TOP[r]
    for i, (m, t, sub, kind, circ) in enumerate(row):
        w = m * MOD
        pos[(r, i)] = (x, w, top)
        if kind == "blank":
            add(f'<rect x="{x + 1}" y="{top + 45}" width="{w - 2}" height="{DEV_H - 90}" fill="#e4e2dc" stroke="#bbb" stroke-dasharray="4 3"/>')
            text(x + w / 2, top + DEV_H / 2 + 4, sub, 10, fill="#999", rotate=-90 if m == 1 else None)
        else:
            fill = {"spd": "#fff7e0", "main": "#ffffff", "mcb3": "#f7f7f7"}.get(kind, "#ffffff")
            add(f'<rect x="{x + 1}" y="{top}" width="{w - 2}" height="{DEV_H}" rx="4" fill="{fill}" stroke="#555" stroke-width="1.5"/>')
            # terminals top/bottom
            for ty in (top + 10, top + DEV_H - 10):
                n = m if m > 1 else 2
                for k in range(n):
                    cx = x + (k + 0.5) * w / n
                    add(f'<circle cx="{cx}" cy="{ty}" r="4" fill="#ccc" stroke="#777"/>')
            # toggle
            tw = min(w - 12, 26 if m == 1 else w - 20)
            add(f'<rect x="{x + (w - tw) / 2}" y="{top + 100}" width="{tw}" height="34" rx="3" fill="#333"/>')
            if kind in ("rcbo", "rcbo3"):
                add(f'<rect x="{x + w / 2 - 6}" y="{top + 140}" width="12" height="8" rx="2" fill="#2e9e4f"/>')
            if m == 1:
                text(x + w / 2, top + 40, t, 11, weight="bold")
                text(x + w / 2 + 4, top + 94, sub, 10, rotate=-90, anchor="start")
            else:
                text(x + w / 2, top + 40, t, 12, weight="bold")
                text(x + w / 2, top + 58, sub, 10, fill="#444")
                if kind == "spd":
                    text(x + w / 2, top + 76, "type 2, 20 kA", 10, fill="#444")
                elif kind == "rcbo3":
                    text(x + w / 2, top + 76, "type A, 30 mA", 10, fill="#444")
                elif kind == "main":
                    text(x + w / 2, top + 76, "hovedafbryder", 10, fill="#444")
                elif kind == "mcb3":
                    text(x + w / 2, top + 76, "→ attic sub-board", 10, fill="#444")
        x += w

# comb busbars across rows 2 and 3 (on the top terminals)
for r in (1, 2):
    top = ROW_TOP[r]
    if r == 1:
        x_start = pos[(1, 2)][0]
        x_end = pos[(1, 4)][0] + MOD
    else:
        x_start = X0
        x_end = X0 + 10 * MOD
    add(f'<rect x="{x_start + 2}" y="{top - 14}" width="{x_end - x_start - 4}" height="10" rx="3" fill="#d9a441" stroke="#9a6d1c"/>')
    if r == 2:
        text((x_start + x_end) / 2, top - 18, "comb busbar L1 · L2 · L3 + N", 10, fill="#7a5512")
    else:
        text(x_start - 4, top - 6, "comb", 10, fill="#7a5512", anchor="end")

# incoming supply: bottom left up the left gutter to main switch top
mx, mw, mtop = pos[(0, 0)]
gutter = [12, 20, 28, 36]
for k, ph in enumerate(["L1", "L2", "L3", "N"]):
    gx = gutter[k]
    tx = mx + (k + 0.5) * mw / 4
    line([(gx, BOARD_H + 12), (gx, mtop - 30 + k * 6), (tx, mtop - 30 + k * 6), (tx, mtop + 10)], C[ph], 4)
text(24, BOARD_H + 28, "supply in", 11, weight="bold")

# main switch out -> SPD top (short links)
sx, sw, stop = pos[(0, 1)]
for k, ph in enumerate(["L1", "L2", "L3", "N"]):
    fx = mx + (k + 0.5) * mw / 4
    tx = sx + (k + 0.5) * sw / 5
    yy = mtop + DEV_H + 14 + k * 6
    line([(fx, mtop + DEV_H - 10), (fx, yy), (tx, yy), (tx, stop + DEV_H - 10)], C[ph], 2.5)
# SPD earth -> right gutter -> PE bar
spe_x = sx + 4.5 * sw / 5
line([(spe_x, stop + DEV_H - 10), (spe_x, stop + DEV_H + 40), (BOARD_W - 22, stop + DEV_H + 40), (BOARD_W - 22, BOARD_H - 40)], C["PE"], 3)

# feeders: main switch out -> row 2 stove, row 2 heat pump, row 2 comb; row 3 comb
feed_y = ROW_TOP[1] - 40
r2 = ROW_TOP[1]
for k, ph in enumerate(["L1", "L2", "L3", "N"]):
    fx = mx + (k + 0.5) * mw / 4
    yy = feed_y + k * 5
    # row 2 feed: stove, heat pump and comb share a feed line along the gap
    line([(fx, mtop + DEV_H - 10), (fx, yy)], C[ph], 3)
    line([(fx, yy), (pos[(1, 4)][0] + MOD - 4 + k, yy)], C[ph], 2)
    for dev in (0, 1):
        dx, dw, _ = pos[(1, dev)]
        n = 5 if dev == 0 else 4
        tx = dx + (min(k, n - 1) + 0.5) * dw / n
        if dev == 1 and ph == "N":
            continue  # heat pump breaker: 4P, N shown on its 4th pole
        line([(tx, yy), (tx, r2 + 10)], C[ph], 2)
    # down the right gutter to row 3 comb
    gx = BOARD_W - 50 + k * 6
    yy3 = ROW_TOP[2] - 30 + k * 4
    line([(pos[(1, 4)][0] + MOD - 4 + k, yy), (gx, yy), (gx, yy3), (X0 + 10 * MOD - 6, yy3), (X0 + 10 * MOD - 6, ROW_TOP[2] - 9)], C[ph], 2)
# row 2 comb feed tap
line([(pos[(1, 2)][0] + 6, feed_y), (pos[(1, 2)][0] + 6, r2 - 9)], "#9a6d1c", 2)

# outgoing cables: stubs from each RCBO bottom, gathered to the bottom
r3b = ROW_TOP[2] + DEV_H
for r in (1, 2):
    for i, (m, t, sub, kind, circ) in enumerate(ROWS[r]):
        if kind == "blank":
            continue
        x, w, top = pos[(r, i)]
        cx = x + w / 2
        y0 = top + DEV_H - 10
        if r == 1:
            line([(cx, y0), (cx, y0 + 26)], "#666", 2.5, "5 3")
        else:
            line([(cx, y0), (cx, BOARD_H - 18)], "#666", 2.5)
text(X0 + 5 * MOD, BOARD_H - 4, "outgoing circuit cables (L + N to each RCBO, PE to the bar)", 10, fill="#555")
text(pos[(1, 0)][0] + 90, ROW_TOP[1] + DEV_H + 40, "row 2 outgoing cables run down the side gutters", 10, fill="#555", anchor="start")

# PE and N bars at the bottom
add(f'<rect x="{X0}" y="{BOARD_H - 60}" width="{6 * MOD}" height="14" rx="3" fill="{C["PE"]}"/>')
text(X0 + 3 * MOD, BOARD_H - 64, "PE (earth) bar", 10, fill=C["PE"], weight="bold")
add(f'<rect x="{X0 + 6.5 * MOD}" y="{BOARD_H - 60}" width="{4 * MOD}" height="14" rx="3" fill="{C["N"]}" opacity="0.85"/>')
text(X0 + 8.5 * MOD, BOARD_H - 64, "N bar (3-phase loads)", 10, fill=C["N"], weight="bold")
line([(gutter[3] + 10, BOARD_H + 12), (gutter[3] + 10, BOARD_H - 53), (X0, BOARD_H - 53)], C["PE"], 4)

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
for s in ["1  Main switch, surge protection, spare",
          "2  Stove (3P+N RCBO), heat pump C32 (kept),",
          "    washer, dishwasher, gas boiler pump",
          "3  Lights, kitchen, Disp and socket RCBOs",
          "    (1 module each), 2 spare"]:
    text(LX, y, s, 11, anchor="start"); y += 16
y += 14
text(LX, y, "Wires", 13, anchor="start", weight="bold"); y += 18
for ph, name in [("L1", "L1 brown"), ("L2", "L2 black"), ("L3", "L3 grey"), ("N", "N blue"), ("PE", "PE green/yellow")]:
    line([(LX, y - 4), (LX + 30, y - 4)], C[ph], 4)
    text(LX + 40, y, name, 11, anchor="start"); y += 18
line([(LX, y - 4), (LX + 30, y - 4)], "#666", 2.5)
text(LX + 40, y, "outgoing circuit cable", 11, anchor="start"); y += 18
add(f'<rect x="{LX}" y="{y - 10}" width="30" height="8" rx="2" fill="#d9a441" stroke="#9a6d1c"/>')
text(LX + 40, y, "comb busbar (feeds the RCBOs)", 11, anchor="start"); y += 30
text(LX, y, "Flow", 13, anchor="start", weight="bold"); y += 18
for s in ["supply → main switch → surge protection",
          "main switch → stove RCBO, heat pump C32",
          "main switch → comb busbars → RCBOs",
          "RCBO → its own circuit (L + N),",
          "earth of every circuit → PE bar"]:
    text(LX, y, s, 11, anchor="start"); y += 16
y += 14
text(LX, y, "Space", 13, anchor="start", weight="bold"); y += 18
for s in ["~31 of 36 modules used, ~5 spare",
          "13 × R9DX RCBO (18 mm, B curve, type A,",
          "30 mA), the RCBO picks per circuit come",
          "from the circuit map"]:
    text(LX, y, s, 11, anchor="start"); y += 16

add("</svg>")
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out))
