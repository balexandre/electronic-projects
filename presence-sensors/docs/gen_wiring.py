#!/usr/bin/env python3
"""Draws wiring.svg (both sensors), wiring-radar.svg and wiring-light.svg. Pins must match ../firmware/presence-sensor.yaml."""
from pathlib import Path

W, H = 900, 600
L = ['5', '6', '7', '8', '9', '10', '20', '21']          # ESP seen from above, USB-C up
R = ['5V', 'G', '3.3', '4', '3', '2', '1', '0']
EX, EY, EW, EH = 190, 100, 210, 370                       # ESP board
PY = lambda i: EY + 34 + i * 43                           # pin row -> y
LX, RX = EX + 16, EX + EW - 16
SX, SW, SP = 640, 200, 62                                 # sensor board, pin spacing
RED, ORG, BLK, YEL, GRN, BLU, PUR, TEAL = '#d62828', '#e8710a', '#222222', '#c99700', '#1b8a3a', '#1769d1', '#8e3bbd', '#0a8f8f'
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
     [(6, '3.3', 'VCC', ORG), (7, 'G', 'GND', BLK), (8, '7', 'SCL', TEAL), (9, '6', 'SDA', PUR)],
     ['ESP seen from above: chip side up, USB-C at the top. VCC goes to 3.3 here, not to 5V.',
      'The ESP has only one G pin, so both black wires (2 and 7) join there.'],
     {'7': (140, 492, 560), '6': (115, 518, 585)}, ghost='wire 2, to the radar’s GND')


def draw_all(file):
    """Both sensors on one ESP: light sensor on the left, radar on the right, one shared G pin."""
    o.clear()
    w, h, ex, ey = 1150, 700, 450, 190
    py = lambda i: ey + 34 + i * 43
    lx, rx = ex + 16, ex + EW - 16
    li, ra = 214, 936                                     # pad x of the light sensor and the radar
    title = 'Both sensors on one ESP32-C3'
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{title}">')
    rect(0, 0, w, h, '#ffffff', 14)
    text(30, 42, title, 24, weight=700)
    rect(ex, ey, EW, EH, '#1d2733', 8)
    rect(ex + 65, ey - 16, 80, 62, '#b9c0c8', 7)
    text(ex + 105, ey + 21, 'USB-C', 15, '#1c2430', 'middle', 700)
    text(ex + 105, ey + 195, 'ESP32-C3', 16, '#dfe6ee', 'middle', 700)
    text(ex + 105, ey + 215, 'Super Mini', 14, '#dfe6ee', 'middle')
    rect(ex + 70, ey + EH - 28, 70, 18, '#e9d9a8', 3)
    text(ex + 105, ey + EH - 14, 'antenna', 12, '#1c2430', 'middle')
    light = {'VCC': 181, 'GND': 224, 'SDA': 267, 'SCL': 310, 'ADDR': 353}
    radar = {'VCC': 224, 'GND': 267, 'OUT': 310, 'RX': 353, 'TX': 396}
    rect(40, 147, 190, 240, '#174a8c', 8)
    text(54, 262, 'BH1750', 19, '#ffffff', weight=700)
    text(54, 283, 'light sensor', 14, '#cfe0f7')
    rect(920, 190, 190, 240, '#174a8c', 8)
    text(1098, 306, 'LD2410C', 19, '#ffffff', 'end', 700)
    text(1098, 327, 'radar', 14, '#cfe0f7', 'end')
    # wires, the ones on top last
    wire(f'M{rx} {py(2)}H775V100H300V{light["VCC"]}H{li}', ORG)
    wire(f'M735 {py(1)}V130H335V{light["GND"]}H{li}', BLK)
    wire(f'M{rx} {py(0)}H{ra}', RED)
    wire(f'M{rx} {py(1)}H{ra}', BLK)
    o.append(f'<circle cx="735" cy="{py(1)}" r="8" fill="{BLK}"/>')
    wire(f'M{rx} {py(4)}H808V{radar["OUT"]}H{ra}', YEL)
    wire(f'M{lx} {py(7)}H395V585H835V{radar["RX"]}H{ra}', BLU)
    wire(f'M{lx} {py(6)}H370V611H860V{radar["TX"]}H{ra}', GRN)
    wire(f'M{lx} {py(1)}H{li}', PUR)
    wire(f'M{lx} {py(2)}H{li}', TEAL)
    for x, y, n, c in [(692, py(0), 1, RED), (892, 224, 1, RED), (692, py(1), '2+7', BLK), (892, 267, 2, BLK), (692, py(4), 3, YEL), (892, 310, 3, YEL),
                       (424, py(7), 4, BLU), (892, 353, 4, BLU), (424, py(6), 5, GRN), (892, 396, 5, GRN), (692, py(2), 6, ORG), (258, 181, 6, ORG),
                       (258, 224, 7, BLK), (424, py(2), 8, TEAL), (258, 310, 8, TEAL), (424, py(1), 9, PUR), (258, 267, 9, PUR)]:
        if n == '2+7':
            rect(x - 21, y - 13, 42, 26, c, 13, 'stroke="#fff" stroke-width="2"')
            text(x, y + 5.5, n, 15, '#fff', 'middle', 700)
        else:
            badge(x, y, n, c)
    used_l = {'6': PUR, '7': TEAL, '20': GRN, '21': BLU}
    used_r = {'5V': RED, 'G': BLK, '3.3': ORG, '3': YEL}
    for i, p in enumerate(L): pin(lx, py(i), p, used_l.get(p), 'l')
    for i, p in enumerate(R): pin(rx, py(i), p, used_r.get(p), 'r')
    for (p, y), c in zip(light.items(), [ORG, BLK, PUR, TEAL, None]): pin(li, y, p, c, 'r')
    text(143, 359, '(leave empty)', 13, '#8fb0dc', 'end')
    for (p, y), c in zip(radar.items(), [RED, BLK, YEL, BLU, GRN]): pin(ra, y, p, c, 'l')
    text(795, 118, 'The black dot is a join: GND from', 15, '#4a5665')
    text(795, 138, 'both sensors ends on the one G pin.', 15, '#4a5665')
    text(30, 654, 'ESP seen from above: chip side up, USB-C at the top. Wires that cross without a black dot do not touch.', 15, '#4a5665')
    text(30, 676, 'Sensor pins are drawn in wiring order: go by the names printed on your boards.', 15, '#4a5665')
    o.append('</svg>')
    (Path(__file__).parent / file).write_text('\n'.join(o) + '\n')


draw_all('wiring.svg')
