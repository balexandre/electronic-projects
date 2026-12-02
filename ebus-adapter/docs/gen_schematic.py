#!/usr/bin/env python3
"""Generate the eBUS front-end schematic (v2-style, fail-safe TX) as SVG."""
import sys

W, H = 1420, 760
out = []
WIRE = 'stroke="#1f4e79" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
PART = 'stroke="#222" stroke-width="2" fill="#fff"'
LINE = 'stroke="#222" stroke-width="2" fill="none" stroke-linecap="round"'


def t(x, y, s, size=13, anchor="start", weight="normal", color="#222"):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    out.append(f'<text x="{x}" y="{y}" font-family="Helvetica,Arial,sans-serif" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def w(*pts):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    out.append(f'<path d="{d}" {WIRE}/>')


def dot(x, y):
    out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#1f4e79"/>')


def gnd(x, y, bus=True, label=True):
    """ground symbol hanging below (x,y)."""
    out.append(f'<path d="M{x} {y} V{y+10} M{x-10} {y+10} H{x+10} M{x-6} {y+15} H{x+6} M{x-2} {y+20} H{x+2}" {LINE}/>')
    if label:
        t(x + 14, y + 18, "GNDB" if bus else "GND", 10, color="#a33" if bus else "#2b6")


def flag(x, y, name, side="right", color="#1f4e79"):
    """net label; wire must already end at (x,y)."""
    tw = 7.2 * len(name) + 12
    if side == "right":
        pts = f"{x},{y} {x+8},{y-9} {x+8+tw},{y-9} {x+8+tw},{y+9} {x+8},{y+9}"
        tx, anc = x + 12, "start"
    elif side == "left":
        pts = f"{x},{y} {x-8},{y-9} {x-8-tw},{y-9} {x-8-tw},{y+9} {x-8},{y+9}"
        tx, anc = x - 12, "end"
    elif side == "up":
        out.append(f'<path d="M{x} {y} V{y-10}" {WIRE}/>')
        y -= 10
        pts = f"{x-tw/2},{y} {x+tw/2},{y} {x+tw/2},{y-18} {x-tw/2},{y-18}"
        out.append(f'<polygon points="{pts}" fill="#eef3f8" stroke="{color}" stroke-width="1.5"/>')
        t(x, y - 5, name, 11, "middle", "bold", color)
        return
    out.append(f'<polygon points="{pts}" fill="#eef3f8" stroke="{color}" stroke-width="1.5"/>')
    t(tx, y + 4, name, 11, anc, "bold", color)


def res_v(x, y1, y2, ref, val, lab="right"):
    m = (y1 + y2) / 2
    w((x, y1), (x, m - 20)); w((x, m + 20), (x, y2))
    out.append(f'<rect x="{x-7}" y="{m-20}" width="14" height="40" {PART}/>')
    if lab == "right":
        t(x + 12, m - 2, ref, 12, weight="bold"); t(x + 12, m + 12, val, 11)
    else:
        t(x - 12, m - 2, ref, 12, "end", "bold"); t(x - 12, m + 12, val, 11, "end")


def res_h(x1, x2, y, ref, val):
    m = (x1 + x2) / 2
    w((x1, y), (m - 20, y)); w((m + 20, y), (x2, y))
    out.append(f'<rect x="{m-20}" y="{y-7}" width="40" height="14" {PART}/>')
    t(m, y - 12, f"{ref} {val}", 11, "middle")


def cap_v(x, y1, y2, ref, val, lab="right"):
    m = (y1 + y2) / 2
    w((x, y1), (x, m - 4)); w((x, m + 4), (x, y2))
    out.append(f'<path d="M{x-11} {m-4} H{x+11} M{x-11} {m+4} H{x+11}" {LINE}/>')
    if lab == "right":
        t(x + 14, m - 2, ref, 12, weight="bold"); t(x + 14, m + 12, val, 11)
    else:
        t(x - 14, m - 2, ref, 12, "end", "bold"); t(x - 14, m + 12, val, 11, "end")


def zener_v(x, yk, ya, ref, val, lab="right"):
    """zener, cathode at top (yk), anode at bottom (ya)."""
    m = (yk + ya) / 2
    w((x, yk), (x, m - 9)); w((x, m + 9), (x, ya))
    out.append(f'<path d="M{x-9} {m+9} L{x+9} {m+9} L{x} {m-9} Z" {PART}/>')
    out.append(f'<path d="M{x-12} {m-13} L{x-9} {m-9} H{x+9} L{x+12} {m-5}" {LINE}/>')
    if lab == "right":
        t(x + 16, m - 2, ref, 12, weight="bold"); t(x + 16, m + 12, val, 11)
    else:
        t(x - 16, m - 2, ref, 12, "end", "bold"); t(x - 16, m + 12, val, 11, "end")


def led_v(x, ya, yk, ref, color):
    """LED, anode top, cathode bottom."""
    m = (ya + yk) / 2
    w((x, ya), (x, m - 9)); w((x, m + 9), (x, yk))
    out.append(f'<path d="M{x-9} {m-9} L{x+9} {m-9} L{x} {m+9} Z" {PART}/>')
    out.append(f'<path d="M{x-9} {m+9} H{x+9}" {LINE}/>')
    out.append(f'<path d="M{x+12} {m-4} l8 -8 M{x+12} {m+4} l8 -8" stroke="#222" stroke-width="1.5"/>')
    t(x + 24, m - 2, ref, 12, weight="bold"); t(x + 24, m + 12, color, 11)


def npn(x, y, ref, val, base_side="left"):
    """body centre (x,y); collector (x+?,y-30) top lead ends at (x+10, y-35) ; returns pins."""
    out.append(f'<circle cx="{x}" cy="{y}" r="20" {PART}/>')
    s = -1 if base_side == "left" else 1
    bx = x + s * 8
    out.append(f'<path d="M{bx} {y-11} V{y+11}" {LINE}/>')
    cx = x - s * 8
    out.append(f'<path d="M{bx} {y-5} L{cx} {y-16} V{y-30}" {LINE}/>')
    out.append(f'<path d="M{bx} {y+5} L{cx} {y+16} V{y+30}" {LINE}/>')
    out.append(f'<path d="M{cx} {y+16} l{s*7} -1 l{s*-3} -6 Z" fill="#222"/>' if True else "")
    out.append(f'<path d="M{bx} {y} H{x + s*30}" {LINE}/>')
    lx = x - s * 26
    t(lx, y - 2, ref, 12, "end" if base_side == "right" else "start", "bold")
    t(lx, y + 12, val, 11, "end" if base_side == "right" else "start")
    return {"c": (cx, y - 30), "e": (cx, y + 30), "b": (x + s * 30, y)}


def comparator(xb, yc, ref, pins, apex_side="right", minus_top=False):
    """triangle: base at xb (inputs), apex 80 px away. returns +/- input and output coords."""
    s = 1 if apex_side == "right" else -1
    xa = xb + s * 80
    out.append(f'<path d="M{xb} {yc-40} L{xa} {yc} L{xb} {yc+40} Z" {PART}/>')
    top, bot = ("−", "+") if minus_top else ("+", "−")
    t(xb + s * 10, yc - 16, top, 15, "middle", "bold")
    t(xb + s * 10, yc + 26, bot, 15, "middle", "bold")
    t(xb + s * 30, yc + 4, ref, 11, "middle", "bold")
    pp, pm, po = pins
    ptop, pbot = (pm, pp) if minus_top else (pp, pm)
    t(xb - s * 4, yc - 24, ptop, 10, "end" if s > 0 else "start", color="#666")
    t(xb - s * 4, yc + 16, pbot, 10, "end" if s > 0 else "start", color="#666")
    t(xa + s * 4, yc - 6, po, 10, "start" if s > 0 else "end", color="#666")
    if minus_top:
        return {"-": (xb, yc - 20), "+": (xb, yc + 20), "o": (xa, yc)}
    return {"+": (xb, yc - 20), "-": (xb, yc + 20), "o": (xa, yc)}


def opto(x, y, ref, led_side="right"):
    """box 100x110 at (x,y) top-left. LED on led_side. returns pins."""
    out.append(f'<rect x="{x}" y="{y}" width="100" height="110" rx="6" {PART}/>')
    lx = x + 75 if led_side == "right" else x + 25
    qx = x + 25 if led_side == "right" else x + 75
    # LED (vertical, anode top)
    m = y + 55
    out.append(f'<path d="M{lx} {y+15} V{m-9} M{lx} {m+9} V{y+95}" {LINE}/>')
    out.append(f'<path d="M{lx-9} {m-9} L{lx+9} {m-9} L{lx} {m+9} Z" {PART}/>')
    out.append(f'<path d="M{lx-9} {m+9} H{lx+9}" {LINE}/>')
    d = -1 if led_side == "right" else 1
    out.append(f'<path d="M{lx+d*14} {m-6} l{d*14} 0 M{lx+d*14} {m+4} l{d*14} 0" stroke="#222" stroke-width="1.5" marker-end="url(#ar)"/>')
    # phototransistor (no base lead)
    bx = qx - d * 6
    out.append(f'<path d="M{bx} {m-14} V{m+14}" {LINE}/>')
    out.append(f'<path d="M{bx} {m-6} L{qx+ d*0} {y+28} V{y+15} M{bx} {m+6} L{qx} {y+82} V{y+95}" {LINE}/>')
    out.append(f'<path d="M{qx} {y+82} l{-d*-2} -8 l{d*6} 3 Z" fill="#222"/>')
    t(x + 50, y - 8, ref, 12, "middle", "bold")
    t(x + 50, y + 128, "PC817C", 11, "middle")
    side_l = "right" if led_side == "right" else "left"
    lxo = x + 100 if led_side == "right" else x
    qxo = x if led_side == "right" else x + 100
    # pin stubs to box edge
    w((lx, y + 15), (lxo, y + 15)); w((lx, y + 95), (lxo, y + 95))
    w((qx, y + 15), (qxo, y + 15)); w((qx, y + 95), (qxo, y + 95))
    return {"a": (lxo, y + 15), "k": (lxo, y + 95), "c": (qxo, y + 15), "e": (qxo, y + 95)}


# ---------------------------------------------------------------- canvas
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
out.append('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#222"/></marker></defs>')
out.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
t(24, 30, "eBUS front-end for an ESP32-C6 dev board (fail-safe TX)", 18, weight="bold")
t(24, 50, "Circuit: xyzroe eBus-TTL adapter (CC BY-NC-SA 4.0), with the v2 changes by r00tat/homeassistant-vaillant-ebus: re-dimensioned values and comparator 1 inputs swapped, so the bus stays free when the ESP is off or booting.", 11, color="#555")

# isolation barrier
out.append(f'<path d="M860 70 V740" stroke="#c33" stroke-width="2" stroke-dasharray="8 6"/>')
t(850, 84, "eBUS side · GNDB · powered from the bus", 12, "end", "bold", "#a33")
t(870, 84, "ESP side · GND · 3.3 V from the C6 board", 12, "start", "bold", "#2b6")
t(860, 754, "isolation: only U1 and U2 cross this line; keep ≥ 3 mm between the two sides", 11, "middle", color="#a33")

# ---------------------------------------------------------------- 1. input + supply (top left)
t(24, 110, "1  Bus input + comparator supply", 13, weight="bold", color="#555")
# X1
out.append(f'<rect x="30" y="140" width="26" height="60" rx="3" {PART}/>')
t(43, 132, "X1", 12, "middle", "bold"); t(43, 222, "eBUS", 11, "middle"); t(43, 236, "any polarity", 10, "middle", color="#666")
w((56, 155), (90, 155)); w((56, 185), (90, 185))
# D1 bridge
out.append(f'<rect x="90" y="135" width="60" height="70" rx="4" {PART}/>')
t(120, 128, "D1", 12, "middle", "bold"); t(120, 220, "DB107 / W04M", 10, "middle")
t(98, 159, "~", 13); t(98, 189, "~", 13); t(140, 152, "+", 13, "middle", "bold"); t(140, 200, "−", 13, "middle", "bold")
w((150, 145), (420, 145))
dot(200, 145); dot(270, 145); dot(388, 145)
flag(420, 145, "VBUS_E")
w((150, 195), (165, 195), (165, 300)); gnd(165, 300, label=False)
zener_v(200, 145, 300, "VD1", "27 V", lab="right"); gnd(200, 300)
res_v(270, 145, 225, "R2", "4.7 kΩ", lab="left")
dot(270, 225)
zener_v(270, 225, 300, "VD3", "7.5 V 2 %", lab="left"); gnd(270, 300, label=False)
w((270, 225), (350, 225))
dot(310, 225)
cap_v(310, 225, 300, "C1", "470 nF", lab="right"); gnd(310, 300)
q2 = npn(380, 225, "Q2", "BC337", base_side="left")
w(q2["c"], (388, 145))
w(q2["e"], (388, 280), (420, 280))
flag(420, 280, "VCC_E")
t(24, 345, "VD1 clamps overvoltage. R2, VD3 and Q2 make", 11, color="#555")
t(24, 360, "the ≈ 6.8 V supply (VCC_E) for the LM393.", 11, color="#555")

# ---------------------------------------------------------------- 2. reference (bottom left)
t(24, 405, "2  Reference divider (shared)", 13, weight="bold", color="#555")
flag(80, 440, "VCC_E", side="up")
res_v(80, 440, 520, "R8", "100 kΩ", lab="right")
dot(80, 520)
res_v(80, 520, 600, "R5", "51 kΩ", lab="right")
dot(80, 600)
res_v(80, 600, 680, "R3", "51 kΩ", lab="right"); gnd(80, 680)
w((80, 520), (240, 520)); dot(190, 520)
flag(240, 520, "REF  0.505·VCC_E ≈ 3.5 V")
cap_v(190, 520, 570, "C2", "100 nF"); gnd(190, 570)
w((80, 600), (240, 600))
flag(240, 600, "QREF  ≈ 1.7 V")
t(330, 735, "Y1 = LM393: pin 8 VCC_E, pin 4 GNDB", 11, color="#555")
cap_v(300, 660, 700, "C9", "100 nF at Y1", lab="right")
w((300, 640), (300, 660)); flag(300, 640, "VCC_E", side="up"); gnd(300, 700)

# ---------------------------------------------------------------- 3. TX path (top right), flows right -> left
t(470, 110, "3  Transmit: ESP TX → U1 → Y1A → Q1 pulls the bus to ≈ 10 V", 13, weight="bold", color="#555")
u1 = opto(810, 150, "U1", led_side="right")
# ESP side of U1
w(u1["a"], (960, 165))
res_h(960, 1060, 165, "R12", "270 Ω")
w((1060, 165), (1230, 165)); dot(1100, 165); dot(1170, 165)
flag(1230, 165, "GPIO2  TX (inverted)", side="right")
w(u1["k"], (960, 245), (960, 270)); gnd(960, 270, bus=False)
res_v(1100, 165, 235, "R13", "1 kΩ")
led_v(1100, 235, 290, "LED", "TX red")
gnd(1100, 290, bus=False)
res_v(1170, 165, 290, "R23", "10 kΩ")
gnd(1170, 290, bus=False)
# bus side of U1
w(u1["c"], (790, 165))
flag(790, 165, "VCC_E", side="left")
y1a = comparator(700, 225, "Y1A", ("3", "2", "1"), apex_side="left", minus_top=True)
w(u1["e"], y1a["+"]); dot(760, 245)
res_v(760, 245, 300, "R1", "4.7 kΩ", lab="right"); gnd(760, 300)
w(y1a["-"], (730, 205))
flag(730, 205, "QREF", side="right")
# output -> Q1
w(y1a["o"], (580, 225)); dot(580, 225)
res_v(580, 150, 225, "R4", "2.2 kΩ", lab="right")
flag(580, 150, "VCC_E", side="up")
q1 = npn(520, 225, "Q1", "BC337", base_side="right")
w(q1["b"], (580, 225))
qc = q1["c"][0]
w(q1["e"], (qc, 300)); gnd(qc, 300)
zener_v(qc, 150, 195, "VD2", "8.2 V 1 W", lab="left")
flag(qc, 150, "VBUS_E", side="up")
t(470, 345, "TX idle → GPIO2 low (inverted UART) → U1 off → Y1A out low → Q1 off → bus free. R23 keeps it so while the ESP is off or booting.", 11, color="#555")
t(470, 360, "Sending a 0 → GPIO2 high → U1 on → Y1A out high → Q1 on → bus held at VD2 + Vce + 2·Vf ≈ 10 V.", 11, color="#555")

# ---------------------------------------------------------------- 4. RX path (bottom right), flows left -> right
t(470, 405, "4  Receive: bus level → Y1B (threshold ≈ 12.5 V) → U2 → ESP RX", 13, weight="bold", color="#555")
flag(480, 440, "VBUS_E", side="up")
res_v(480, 440, 530, "R6", "220 kΩ", lab="left")
dot(480, 530)
res_v(480, 530, 620, "R7", "100 kΩ", lab="left"); gnd(480, 620)
y1b = comparator(600, 550, "Y1B", ("5", "6", "7"), apex_side="right")
w((480, 530), y1b["+"]); dot(540, 530)
w((540, 530), (540, 470))
res_h(540, 700, 470, "R9", "2 MΩ (hysteresis)")
w((700, 470), (700, 550)); dot(700, 550)
w(y1b["-"], (580, 570), (580, 640))
flag(580, 640, "REF", side="right")
w(y1b["o"], (790, 550), (790, 575), (810, 575))
u2 = opto(810, 480, "U2", led_side="left")
w((800, 495), u2["a"])
res_v(770, 440, 495, "R10", "1.5 kΩ", lab="left")
w((770, 495), (800, 495))
flag(770, 440, "VCC_E", side="up")
# ESP side of U2
w(u2["c"], (1040, 495)); dot(1040, 495); dot(1120, 495)
w((1040, 495), (1230, 495))
flag(1230, 495, "GPIO3  RX", side="right")
res_v(1040, 430, 495, "R11", "10 kΩ", lab="left")
flag(1040, 430, "3V3", side="up", color="#2b6")
res_v(1120, 420, 455, "R14", "1 kΩ")
flag(1120, 420, "3V3", side="up", color="#2b6")
led_v(1120, 455, 495, "LED", "RX yellow")
w(u2["e"], (960, 575), (960, 600)); gnd(960, 600, bus=False)
t(470, 690, "Bus high (logic 1, 15–24 V): Y1B out off → U2 off → RX high.  Bus low (logic 0, 9–12 V): Y1B out low → U2 on → RX low.", 11, color="#555")
t(470, 705, "RX is not inverted. The UART is 2400 baud 8N1.", 11, color="#555")

out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(o for o in out if o))
