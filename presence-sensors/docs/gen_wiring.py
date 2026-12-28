#!/usr/bin/env python3
"""Draws wiring-radar.svg and wiring-light.svg. Pins must match ../firmware/presence-sensor.yaml."""
from pathlib import Path

W, H = 900, 600
L = ['5', '6', '7', '8', '9', '10', '20', '21']          # ESP seen from above, USB-C up
R = ['5V', 'G', '3.3', '4', '3', '2', '1', '0']
EX, EY, EW, EH = 190, 100, 210, 370                       # ESP board
PY = lambda i: EY + 34 + i * 43                           # pin row -> y
LX, RX = EX + 16, EX + EW - 16
SX, SW, SP = 640, 200, 62                                 # sensor board, pin spacing
RED, ORG, BLK, YEL, GRN, BLU, PUR = '#d62828', '#e8710a', '#222222', '#c99700', '#1b8a3a', '#1769d1', '#8e3bbd'
o = []


def text(x, y, t, size=16, fill='#1c2430', anchor='start', weight=400):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')


def rect(x, y, w, h, fill, rx=6, extra=''):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>')


def pin(x, y, name, colour, side):
    """A pad with its name printed inside the board. Unused pins (colour None) are faded."""
    o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{colour or "#56616f"}" stroke="#fff" stroke-width="{2.5 if colour else 0}"/>')
    text(x + (17 if side == 'l' else -17), y + 6, name, 18 if colour else 15, '#ffffff' if colour else '#8b97a6',
         'start' if side == 'l' else 'end', 700 if colour else 400)


def wire(d, colour):
    o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="11" stroke-linejoin="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="5.5" stroke-linejoin="round" stroke-linecap="round"/>')


def badge(x, y, n, colour):
    o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{colour}" stroke="#fff" stroke-width="2"/>')
    text(x, y + 5.5, n, 15, '#fff', 'middle', 700)


def draw(file, title, sensor, sub, pins, wires, notes, loops, ghost=None):
    """wires: (number, esp pin, sensor pin, colour). loops: esp left pin -> (x of the drop, y under the board, x of the rise)."""
    o.clear()
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{title}">')
    rect(0, 0, W, H, '#ffffff', 14)
    text(30, 42, title, 24, weight=700)
    esp = {e: c for _, e, _, c in wires}
    sen = {s: c for _, _, s, c in wires}
    SY, SH = EY, SP * (len(pins) - 1) + 68
    sy = lambda s: SY + 34 + pins.index(s) * SP
    # boards
    rect(EX, EY, EW, EH, '#1d2733', 8)
    rect(EX + 65, EY - 16, 80, 62, '#b9c0c8', 7)
    text(EX + 105, EY + 21, 'USB-C', 15, '#1c2430', 'middle', 700)
    text(EX + 105, EY + 175, 'ESP32-C3', 16, '#dfe6ee', 'middle', 700)
    text(EX + 105, EY + 195, 'Super Mini', 14, '#dfe6ee', 'middle')
    rect(EX + 70, EY + EH - 28, 70, 18, '#e9d9a8', 3)
    text(EX + 105, EY + EH - 14, 'antenna', 12, '#1c2430', 'middle')
    rect(SX, SY, SW, SH, '#174a8c', 8)
    text(SX + 188, SY + SH / 2 - 4, sensor, 19, '#ffffff', 'end', 700)
    text(SX + 188, SY + SH / 2 + 17, sub, 14, '#cfe0f7', 'end')
    # wires
    if ghost:
        y = PY(R.index('G'))
        o.append(f'<path d="M{RX} {y}L{EX + EW + 38} {EY - 14}" stroke="{BLK}" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round"/>')
        text(EX + EW + 48, EY - 16, ghost, 14, '#4a5665')
    straight = [w for w in wires if w[1] in R]
    for n, e, s, c in straight:
        y0, y1 = PY(R.index(e)), sy(s)
        x = {'5V': 560, 'G': 530, '3': 500, '3.3': 490}[e]
        wire(f'M{RX} {y0}H{x}V{y1}H{SX + 16}', c)
        badge(EX + EW + 32, y0, n, c); badge(SX - 28, y1, n, c)
    for n, e, s, c in wires:
        if e in L:
            dx, by, x = loops[e]
            y0, y1 = PY(L.index(e)), sy(s)
            wire(f'M{LX} {y0}H{dx}V{by}H{x}V{y1}H{SX + 16}', c)
            badge(EX - 26, y0, n, c); badge(SX - 28, y1, n, c)
    for i, p in enumerate(L): pin(LX, PY(i), p, esp.get(p), 'l')
    for i, p in enumerate(R): pin(RX, PY(i), p, esp.get(p), 'r')
    for p in pins: pin(SX + 16, sy(p), p, sen.get(p), 'l')
    if 'ADDR' in pins: text(SX + 86, sy('ADDR') + 6, '(leave empty)', 13, '#8fb0dc')
    for i, t in enumerate(notes): text(30, 562 + i * 22, t, 15, '#4a5665')
    o.append('</svg>')
    (Path(__file__).parent / file).write_text('\n'.join(o) + '\n')


draw('wiring-radar.svg', 'Step 1: the radar, 5 wires', 'LD2410C', 'radar', ['VCC', 'GND', 'OUT', 'RX', 'TX'],
     [(1, '5V', 'VCC', RED), (2, 'G', 'GND', BLK), (3, '3', 'OUT', YEL), (4, '21', 'RX', BLU), (5, '20', 'TX', GRN)],
     ['ESP seen from above: chip side up, USB-C at the top. Radar pins are drawn in wiring order:',
      'go by the names printed on your board, not by their position in this picture.'],
     {'21': (140, 492, 560), '20': (115, 518, 585)})
draw('wiring-light.svg', 'Step 2: the light sensor, 4 wires', 'BH1750', 'GY-302, light', ['VCC', 'GND', 'SCL', 'SDA', 'ADDR'],
     [(6, '3.3', 'VCC', ORG), (7, 'G', 'GND', BLK), (8, '7', 'SCL', BLU), (9, '6', 'SDA', PUR)],
     ['ESP seen from above: chip side up, USB-C at the top. VCC goes to 3.3 here, not to 5V.',
      'The ESP has only one G pin, so both black wires (2 and 7) join there.'],
     {'7': (140, 492, 560), '6': (115, 518, 585)}, ghost='wire 2, to the radar’s GND')
