"""Resistor sweeps used to pick R1/R12 (tx), R10/R11/R14 (rx) and R6 (thr). Usage: python3 sweep.py tx|rx|thr"""
import sys, sim
BIT = sim.BIT
def tx(vals, prm):
    pwl, bits, t0, t_end = sim.uart_pwl([0x55])
    an = (f"tran 0.5u {t_end:.6g}\nlet vb_ = v(busa,busb)\n"
          "meas tran a when vb_=14.4 fall=1\nmeas tran b when vb_=14.4 rise=1\nmeas tran vlo min vb_\n"
          "meas tran c when v(rx,gnde)=1.65 fall=1\nmeas tran d when v(rx,gnde)=1.65 rise=1\n"
          "let w = b-a\nlet wr = d-c\nprint w wr")
    p = dict(vals); p.update(prm)
    v, _ = sim.run(sim.build(p, an, gpio=sim.gpio_driver("pwl", pwl)), "x")
    return v
def thr(vals):
    an = ("tran 2u 40m\nlet vb_ = v(busa,busb)\n"
          "meas tran t_fall when v(rx,gnde)=1.65 fall=1\nmeas tran t_rise when v(rx,gnde)=1.65 rise=1\n"
          "meas tran vf find vb_ at=t_fall\nmeas tran vr find vb_ at=t_rise")
    p = dict(vals); p.update(vsup="PWL(0 20 1m 20 20m 8 39m 20 40m 20)")
    v, _ = sim.run(sim.build(p, an), "y")
    return v
mode = sys.argv[1]
if mode == "tx":
    for r12 in ("270", "560", "1k"):
        for r1 in ("4.7k", "2.2k"):
            row = []
            for ctr, cs in ((3, 1), (4, 4), (0.7, 1)):
                v = tx(dict(R12=r12, R1=r1), dict(ctr1=ctr, ctr2=3, cs=cs))
                row.append(f"CTR{int(ctr*100)}%/x{cs}: {((v.get('w',0))-BIT)*1e6:+6.1f}us lo={v.get('vlo',0):.2f}")
            print(f"R12={r12:4} R1={r1:5} | " + " | ".join(row))
elif mode == "rx":
    for r10, r14, r11 in (("1.5k", "1k", "10k"), ("1.5k", "1k", "4.7k"), ("1.5k", "2.2k", "4.7k"), ("1.5k", "2.2k", "2.2k"), ("2.2k", "2.2k", "4.7k")):
        row = []
        for ctr, cs in ((3, 1), (4, 4), (0.7, 1)):
            bpwl, bits, t0, t_end = sim.bus_pwl([0x55], 20, 10)
            an = (f"tran 0.5u {t_end:.6g}\nmeas tran c when v(rx,gnde)=1.65 fall=1\n"
                  "meas tran d when v(rx,gnde)=1.65 rise=1\nmeas tran rxlo min v(rx,gnde)\nlet wr = d-c\nprint wr")
            p = dict(R10=r10, R14=r14, R11=r11, vsup=f"PWL({bpwl})", ctr2=ctr, cs=cs)
            v, _ = sim.run(sim.build(p, an, gpio="low"), "z")
            row.append(f"CTR{int(ctr*100)}%/x{cs}: {(v.get('wr',0)-BIT)*1e6:+6.1f}us lo={v.get('rxlo',9):.2f}")
        print(f"R10={r10:4} R14={r14:4} R11={r11:4} | " + " | ".join(row))
elif mode == "thr":
    for r6 in ("220k", "240k", "250k"):
        v = thr(dict(R6=r6))
        print(f"R6={r6}: falls {v['vf']:.2f} V, rises {v['vr']:.2f} V, centre {(v['vf']+v['vr'])/2:.2f} V")
