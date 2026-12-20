"""Draws the camera placement plan (placement.svg) from the house model.

    python3 gen_plan.py path/to/our-dk-home/data/home.json

The house, garage, hedges and paths come from balexandre/our-dk-home (data/home.json, metres;
u runs along the house, v from the driveway towards the garden). The cameras are in CAMS below.
Room names are left out on purpose: the repository is public.
"""
import json, math, os, sys

home = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '../../../../our-dk-home/data/home.json'))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'placement.svg')

S = 34                                   # pixels per metre
U0, V0, U1, V1 = -10.5, -11.5, 32.5, 29  # drawn area in metres
W, H = (U1 - U0) * S, (V1 - V0) * S
def P(u, v): return (u - U0) * S, (v - V0) * S
def pts(poly): return ' '.join('%.1f,%.1f' % P(u, v) for u, v in poly)

# Cameras: (number, label, kind, (u, v), aim (du, dv), range m, half angle deg, label anchor (u, v), text-anchor)
# Half angle 51 = the G5 Turret Ultra's 102.4 degree horizontal view.
# kind: new = new wired camera, wired = battery camera swapped for a wired one, battery = stays on battery
CAMS = [
    (1, 'Entrance (new)',             'new',     (4.5, -0.25),   (-0.94, -0.342), 14, 51, (-6.0, -9.6), 'start'),
    (2, 'Driveway + garage door',     'wired',   (16.3, -0.25),  (-1.0, -0.55), 15, 51, (15.9, -9.6), 'end'),
    (3, 'Gate + yard + east path',    'wired',   (16.85, -0.75), (0.743, 0.669), 15, 51, (27.2, 4.2), 'middle'),
    (4, 'Garden (new)',               'new',     (12.95, 11.82), (-0.643, 0.766), 18, 51, (-2.0, 23.4), 'middle'),
    (None, 'Doorbell',                'battery', (6.0, -0.25),   (-1.0, -1.0),  4.3, 40, (6.0, -5.4), 'middle'),
    (None, 'Apple tree',              'battery', (27.98, 10.6),  (-1.0, -1.0),  6.3, 35, (28.0, 13.6), 'middle'),
]
COL = {'new': '#16a34a', 'wired': '#ea580c', 'battery': '#2563eb'}

def footprints():
    # outer outline of each building: the room boxes grown by the exterior wall thickness
    out = []
    others = ('living', 'garage', 'office')                    # the main wing is every other room
    groups = ([r for r in home['rooms'] if r['id'] not in others],
              [r for r in home['rooms'] if r['id'] == 'living'],
              [r for r in home['rooms'] if r['id'] in ('garage', 'office')])
    for rs in groups:
        us = [p[0] for r in rs for p in r['polygon']]; vs = [p[1] for r in rs for p in r['polygon']]
        out.append([(min(us) - .43, min(vs) - .43), (max(us) + .43, min(vs) - .43), (max(us) + .43, max(vs) + .43), (min(us) - .43, max(vs) + .43)])
    return out

def hit(apex, ang, r, walls):
    """Distance along a ray from the camera to the first building wall, or r."""
    u, v = apex; du, dv = math.cos(ang), math.sin(ang); best = r
    for (a1, b1), (a2, b2) in walls:
        eu, ev = a2 - a1, b2 - b1
        den = du * ev - dv * eu
        if abs(den) < 1e-12: continue
        t = ((a1 - u) * ev - (b1 - v) * eu) / den       # along the ray
        k = ((a1 - u) * dv - (b1 - v) * du) / den       # along the wall
        if 1e-6 < t < best and 0 <= k <= 1: best = t
    return best

def view(apex, aim, r, half):
    """What the camera sees: its view angle cut off by range and by the buildings (line of sight)."""
    walls = [(f[i], f[(i + 1) % len(f)]) for f in footprints() for i in range(len(f))]
    a = math.atan2(aim[1], aim[0]); n = int(half * 8)
    pts_ = [apex]
    for i in range(-n, n + 1):
        ang = a + math.radians(half) * i / n
        d = hit(apex, ang, r, walls)
        pts_.append((apex[0] + d * math.cos(ang), apex[1] + d * math.sin(ang)))
    return 'M' + 'L'.join('%.1f %.1f' % P(*q) for q in pts_) + 'Z'

site = home['site']
o = []
o.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Helvetica, Arial, sans-serif">' % (W, H, W, H))
o.append('<rect width="100%" height="100%" fill="#f8fafc"/>')

# Mask: views are drawn on the plot only, outside the buildings (the street gets a privacy mask in Protect)
o.append('<defs><mask id="outside"><polygon points="%s" fill="white"/>' % pts(site['plot']['polygon']))
for f in footprints():
    o.append('<polygon points="%s" fill="black"/>' % pts(f))
for w in home['walls']:
    (x1, y1), (x2, y2) = P(*w['a']), P(*w['b'])
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="black" stroke-width="%.1f" stroke-linecap="square"/>' % (x1, y1, x2, y2, w['thickness'] * S))
o.append('</mask></defs>')

# Plot (lawn), paving, hedges, plants
o.append('<polygon points="%s" fill="#dcfce7"/>' % pts(site['plot']['polygon']))
pave = {'deck': '#e7d3b5'}
for a in site['areas']:
    o.append('<polygon points="%s" fill="%s" stroke="#cbd5e1"/>' % (pts(a['polygon']), pave.get(a['kind'], '#e2e8f0')))
for f in site['fences']:
    wid = (f.get('width') or (0.9 if f['kind'] == 'hedge' else 0.1)) * S
    col = '#4d7c0f' if f['kind'] == 'hedge' else '#78716c'
    o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round" opacity="0.85"/>' % (pts(f['points']), col, wid))
for p in site['plants']:
    x, y = P(p['x'], p['y'])
    o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="0.7"/>' % (x, y, p['d'] / 2 * S, '#65a30d' if p.get('kind') == 'tree' else '#84cc16'))

# Buildings: plain outlines, no inside walls, rooms, windows or doors (the repository is public)
def inside_fp(u, v):
    return any(f[0][0] - 1e-6 <= u <= f[1][0] + 1e-6 and f[0][1] - 1e-6 <= v <= f[2][1] + 1e-6 for f in footprints())
for f in footprints():
    o.append('<polygon points="%s" fill="none" stroke="#334155" stroke-width="10" stroke-linejoin="miter"/>' % pts(f))
for f in footprints():
    o.append('<polygon points="%s" fill="#ffffff"/>' % pts(f))
# The short garden wall between house and garage, and its gate: the only way into the garden
for w in home['walls']:
    if not inside_fp((w['a'][0] + w['b'][0]) / 2, (w['a'][1] + w['b'][1]) / 2):
        (x1, y1), (x2, y2) = P(*w['a']), P(*w['b'])
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#334155" stroke-width="%.1f"/>' % (x1, y1, x2, y2, max(w['thickness'] * S, 4)))
for op in home['openings']:
    if 'gate' in op.get('note', ''):
        (x1, y1), (x2, y2) = P(*op['a']), P(*op['b'])
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#f59e0b" stroke-width="9"/>' % (x1, y1, x2, y2))

# Camera views, then the camera dots and labels on top
o.append('<g mask="url(#outside)">')
for n, lab, kind, apex, aim, r, half, _, _ in CAMS:
    c = COL[kind]
    dash = ' stroke-dasharray="6 5"' if kind == 'battery' else ''
    o.append('<path d="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="2"%s/>' % (view(apex, aim, r, half), c, '0.10' if kind == 'battery' else '0.18', c, dash))
o.append('</g>')
for n, lab, kind, apex, aim, r, half, (lu, lv), anchor in CAMS:
    c = COL[kind]; x, y = P(*apex); lx, ly = P(lu, lv)
    o.append('<circle cx="%.1f" cy="%.1f" r="11" fill="%s" stroke="white" stroke-width="3"/>' % (x, y, c))
    if n:
        o.append('<text x="%.1f" y="%.1f" fill="white" font-size="13" font-weight="700" text-anchor="middle">%d</text>' % (x, y + 4.5, n))
    o.append('<text x="%.1f" y="%.1f" fill="%s" font-size="19" font-weight="700" text-anchor="%s" stroke="#f8fafc" stroke-width="5" paint-order="stroke">%s%s</text>' % (lx, ly, c, anchor, '%d  ' % n if n else '', lab))

# Place names
def text(u, v, s, size=16, col='#475569', anchor='middle', weight='400', rot=0):
    x, y = P(u, v)
    tr = ' transform="rotate(%d %.1f %.1f)"' % (rot, x, y) if rot else ''
    o.append('<text x="%.1f" y="%.1f" fill="%s" font-size="%d" font-weight="%s" text-anchor="%s" letter-spacing="1"%s>%s</text>' % (x, y, col, size, weight, anchor, tr, s))
text(5.0, -3.3, 'DRIVEWAY')
text(3.5, -8.2, 'hedge', 14, '#3f6212')
text(23.5, 3.0, 'YARD')
text(8.0, 19.5, 'GARDEN', 20, '#3f6212')
text(14.7, 10.3, 'TERRACE', 11, '#78350f', rot=-90)
text(-10.0, -1.2, 'STREET', 18, '#0f172a', weight='700', rot=-90)
text(-7.9, -2.2, '→ only way in', 14, '#0f172a', 'start', '700')
text(15.6, -0.7, 'gate', 12, '#92400e', 'end', '700')

# Legend
lx, ly = P(-9.6, 25.0)
leg = [('new', 'new wired camera'), ('wired', 'battery camera swapped for a wired one'), ('battery', 'battery camera that stays (dashed view)')]
o.append('<rect x="%.1f" y="%.1f" width="420" height="128" rx="8" fill="white" stroke="#cbd5e1"/>' % (lx - 14, ly - 30))
for i, (k, s) in enumerate(leg):
    o.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/>' % (lx, ly - 6 + i * 28, COL[k]))
    o.append('<text x="%.1f" y="%.1f" font-size="15" fill="#1e293b">%s</text>' % (lx + 18, ly - 1 + i * 28, s))
o.append('<text x="%.1f" y="%.1f" font-size="13" fill="#64748b">Views stop at walls; their length is drawn short. Approximate.</text>' % (lx, ly + 80))

# North arrow (meta.north is the north direction in u/v)
nu, nv = home['meta']['north']
cx, cy = P(29.5, 24.5)
o.append('<g><circle cx="%.1f" cy="%.1f" r="28" fill="white" stroke="#94a3b8" stroke-width="2"/>' % (cx, cy))
o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#0f172a" stroke-width="4" stroke-linecap="round"/>' % (cx - nu * 18, cy - nv * 18, cx + nu * 20, cy + nv * 20))
o.append('<text x="%.1f" y="%.1f" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">N</text></g>' % (cx + nu * 42, cy + nv * 42 + 6))
# Scale bar, 5 m
sx, sy = P(23.0, 28.0)
o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#0f172a" stroke-width="3"/><text x="%.1f" y="%.1f" font-size="13" fill="#0f172a">5 m</text>' % (sx, sy, sx + 5 * S, sy, sx + 5 * S + 8, sy + 5))

o.append('</svg>')
open(OUT, 'w').write('\n'.join(o) + '\n')
print('wrote', OUT)
