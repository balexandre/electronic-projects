#!/usr/bin/env python3
"""Draw the simulated waveforms (wrdata files from sim.py --plots DIR) as one SVG."""
import sys

W, PH, ML, MR, MT, GAP = 900, 170, 70, 30, 40, 70


def load(path, ncols):
    rows = []
    with open(path) as f:
        for line in f:
            p = line.split()
            if len(p) >= 2 * ncols:
                rows.append([float(p[0])] + [float(p[2 * i + 1]) for i in range(ncols)])
    return rows


def decimate(rows, t0, t1, n=1500):
    sel = [r for r in rows if t0 <= r[0] <= t1]
    step = max(1, len(sel) // n)
    out = sel[::step]
    # keep the extremes of each bucket so edges stay sharp
    return out


def panel(out, y0, title, rows, t0, t1, traces, vmax, ylabel):
    pw = W - ML - MR
    out.append(f'<text x="{ML}" y="{y0 - 12}" font-size="14" font-weight="bold" fill="#222">{title}</text>')
    out.append(f'<rect x="{ML}" y="{y0}" width="{pw}" height="{PH}" fill="#fafafa" stroke="#bbb"/>')
    for v in range(0, int(vmax) + 1, 5 if vmax > 10 else 1):
        y = y0 + PH - v / vmax * PH
        out.append(f'<line x1="{ML}" y1="{y:.1f}" x2="{ML + pw}" y2="{y:.1f}" stroke="#e4e4e4"/>')
        out.append(f'<text x="{ML - 6}" y="{y + 4:.1f}" font-size="11" text-anchor="end" fill="#555">{v}</text>')
    out.append(f'<text x="{ML - 45}" y="{y0 + PH / 2}" font-size="11" fill="#555" '
               f'transform="rotate(-90 {ML - 45} {y0 + PH / 2})" text-anchor="middle">{ylabel}</text>')
    for ms in range(0, int((t1 - t0) * 1000) + 1):
        x = ML + (ms / 1000) / (t1 - t0) * pw
        out.append(f'<text x="{x:.1f}" y="{y0 + PH + 15}" font-size="11" text-anchor="middle" fill="#555">{ms}</text>')
    sel = decimate(rows, t0, t1)
    lx = ML + pw - 10
    for i, (col, name, color, scale) in enumerate(traces):
        pts = " ".join(f"{ML + (r[0] - t0) / (t1 - t0) * pw:.1f},{y0 + PH - min(r[col] * scale, vmax) / vmax * PH:.1f}"
                       for r in sel)
        out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.6"/>')
        out.append(f'<text x="{lx}" y="{y0 + 16 + i * 15}" font-size="12" text-anchor="end" fill="{color}" '
                   f'font-weight="bold">{name}</text>')


def main(d, outpath):
    tx = load(f"{d}/tx.dat", 4)   # bus, tx pin, rx, vcc
    rx = load(f"{d}/rx.dat", 4)   # bus, rx, nrx, ref
    H = MT + 2 * (PH + GAP) + 10
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="Helvetica,Arial,sans-serif">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
           f'<text x="{ML}" y="22" font-size="16" font-weight="bold" fill="#222">eBUS front-end, ngspice '
           f'(time in ms, 2400 baud)</text>']
    t0 = 0.0
    t1 = t0 + 9e-3
    panel(out, MT + 25, "ESP sends 0x00 0x55 0xFF: TX pin (×5 for scale), bus, own echo on RX (×5)", tx, t0, t1,
          [(1, "bus (V)", "#1f4e79", 1), (2, "TX pin ×5", "#c0392b", 5), (3, "RX ×5", "#d4a017", 5)],
          25, "volts")
    panel(out, MT + 25 + PH + GAP, "Another device sends 0x00 0x55 (bus 20 V / 10 V): bus and ESP RX (×5)", rx,
          t0, t1 - 4e-3, [(1, "bus (V)", "#1f4e79", 1), (2, "RX ×5", "#d4a017", 5)], 25, "volts")
    out.append("</svg>")
    with open(outpath, "w") as f:
        f.write("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
