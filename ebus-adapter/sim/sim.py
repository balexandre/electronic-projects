#!/usr/bin/env python3
"""Simulate the eBUS front-end (docs/schematic.svg) with ngspice.

Runs ngspice in a container (image "ngspice-local", built from the Dockerfile here) and prints a
pass/fail table. --plots out writes waveform data to sim/out/ (git-ignored) for plot.py.
--original runs the r00tat v2 values (R1 4.7k, R6 220k, R12 270) for comparison.
--board v22 uses the MMBT2222A transistors of the r00tat v2.2 SMD board instead of BC337.
Usage: python3 sim.py [--plots out] [--original] [--board v22]
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BIT = 1 / 2400  # 416.67 us
QMODEL = "BC337"   # --board v22: MMBT2222A (SMD board)

# Component values (THT build). Change here to try variants.
VALUES = dict(
    R1="2.2k", R2="4.7k", R3="51k", R4="2.2k", R5="51k", R6="240k", R7="100k", R8="100k",
    R9="2Meg", R10="1.5k", R11="10k", R12="560", R13="1k", R14="1k", R23="10k",
    C1="470n", C2="100n", C9="100n",
)

CIRCUIT = """
* ---- bus: regulated supply (setpoint vsup) with current limit ilim, floating against GNDB ----
Vsup sup busb {vsup}
Rset sup busb 1Meg
Bsup busb bsa I = {ilim}*tanh((V(sup,busb)-V(busa,busb))/0.5)
Vm busa bsa 0
Rflt busb 0 1G
Cbus busa busb 10n
{extra_load}
* ---- input + supply (GNDB = node 0) ----
DB1 busa vb DBR
DB2 busb vb DBR
DB3 0 busa DBR
DB4 0 busb DBR
DVD1 0 vb DZ27
R2 vb nb {R2}
DVD3 0 nb {dz75}
C1 nb 0 {C1}
Q2 vb nb vcc {qm}
C9 vcc 0 {C9}
* ---- reference ----
R8 vcc ref {R8}
R5 ref qref {R5}
R3 qref 0 {R3}
C2 ref 0 {C2}
* ---- TX: U1 -> Y1A -> Q1 ----
XU1 a1 gnde vcc ntxe PC817 ctr={ctr1} cscale={cs}
R1 ntxe 0 {R1}
XY1A ntxe qref vcc 0 o1 LM393H
R4 vcc o1 {R4}
Q1 q1c o1 0 {qm}
DVD2 q1c vb DZ82
* ---- RX: Y1B -> U2 ----
R6 vb nrx {R6}
R7 nrx 0 {R7}
R9 o2 nrx {R9}
XY1B nrx ref vcc 0 o2 LM393H
R10 vcc a2 {R10}
XU2 a2 o2 rx gnde PC817 ctr={ctr2} cscale={cs}
* ---- ESP side (GND = gnde) ----
Rgnd gnde 0 1G
V3 v3 gnde 3.3
{gpio}
R12 tx a1 {R12}
R13 tx l1 {R13}
DTX l1 gnde DLED
R23 tx gnde {R23}
R11 v3 rx {R11}
R14 v3 l2 {R14}
DRX l2 rx DLED
"""


def gpio_driver(mode, pwl=None):
    if mode == "off":       # ESP unpowered / pin high-Z: only R23
        return "* GPIO high-Z"
    if mode == "pullup":    # booting with an (unexpected) internal 45k pull-up
        return "Rpu v3 tx 45k"
    if mode == "low":
        return "Vg g gnde 0\nRg g tx 30"
    if mode == "high":
        return "Vg g gnde 3.3\nRg g tx 30"
    return f"Vg g gnde PWL({pwl})\nRg g tx 30"


def uart_pwl(bytes_, t0=200e-6, invert=True, edge=50e-9, idle_after=2e-3):
    """UART 8N1 frames back to back. Returns (pwl string, list of (t_start, t_end, bit))."""
    bits = []
    for b in bytes_:
        bits += [0] + [(b >> i) & 1 for i in range(8)] + [1]
    hi, lo = (0.0, 3.3) if invert else (3.3, 0.0)   # pin level for logic 1 / logic 0
    pts = [(0, hi), (t0, hi)]
    t = t0
    prev = 1
    for bit in bits:
        if bit != prev:
            pts.append((t, hi if prev else lo))
            pts.append((t + edge, hi if bit else lo))
        prev = bit
        t += BIT
    if prev != 1:
        pts.append((t, lo))
        pts.append((t + edge, hi))
    t_end = t + idle_after
    pts.append((t_end, hi))
    return " ".join(f"{a:.9g} {b:.4g}" for a, b in pts), bits, t0, t_end


def bus_pwl(bytes_, v_hi, v_lo, t0=200e-6, edge=3e-6, idle_after=2e-3):
    """Another bus participant sending: bus supply voltage toggles between v_hi and v_lo."""
    bits = []
    for b in bytes_:
        bits += [0] + [(b >> i) & 1 for i in range(8)] + [1]
    pts = [(0, v_hi), (t0, v_hi)]
    t, prev = t0, 1
    for bit in bits:
        if bit != prev:
            pts.append((t, v_hi if prev else v_lo))
            pts.append((t + edge, v_hi if bit else v_lo))
        prev = bit
        t += BIT
    t_end = t + idle_after
    pts.append((t_end, v_hi))
    return " ".join(f"{a:.9g} {b:.4g}" for a, b in pts), bits, t0, t_end


def run(netlist, name):
    path = os.path.join(HERE, f"_{name}.cir")
    with open(path, "w") as f:
        f.write(netlist)
    r = subprocess.run(
        ["docker", "run", "--rm", "-v", f"{HERE}:/w", "ngspice-local", "ngspice", "-b", f"_{name}.cir"],
        capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    vals = {}
    for m in re.finditer(r"^\s*([a-z_0-9]+)\s*=\s*([-+0-9.eE]+)", out, re.M):
        vals[m.group(1)] = float(m.group(2))
    if "rror" in out and not vals:
        print(out[-3000:])
        raise SystemExit(f"ngspice failed for {name}")
    return vals, out


def build(params, analysis, gpio="off", extra_load=""):
    p = dict(VALUES)
    p.update(dict(vsup="DC 20", ilim="50m", ctr1=3, ctr2=3, cs=1, dz75="DZ75", qm=QMODEL))
    p.update(params)
    if analysis.startswith("tran"):
        first, rest = analysis.split("\n", 1)
        rest = "\n".join(l.replace("v(rx,gnde)", "rxv") if l.startswith("meas") else l
                         for l in rest.split("\n"))
        analysis = first + "\nlet rxv = v(rx)-v(gnde)\n" + rest
    p["gpio"] = gpio_driver(gpio) if gpio in ("off", "pullup", "low", "high") else gpio
    p["extra_load"] = extra_load
    return (f"* eBUS front-end\n.include models.lib\n" + CIRCUIT.format(**p)
            + "\n.options reltol=1e-4 rshunt=1e10 itl1=500\n.control\n" + analysis + "\n.endc\n.end\n")


# ----------------------------------------------------------------------------------------------
results = []


def check(name, ok, detail):
    results.append((name, ok, detail))


def main():
    global QMODEL
    if "--board" in sys.argv and sys.argv[sys.argv.index("--board") + 1] == "v22":
        QMODEL = "MMBT2222A"
        print("Transistors: MMBT2222A (r00tat v2.2 board)")
    if "--original" in sys.argv:   # the r00tat v2 values, for comparison
        VALUES.update(R1="4.7k", R6="220k", R12="270")
    plots = None
    if "--plots" in sys.argv:
        plots = sys.argv[sys.argv.index("--plots") + 1]
        os.makedirs(os.path.join(HERE, plots), exist_ok=True)

    # 1. DC: ESP off, bus at 15 / 20 / 24 V -----------------------------------------------
    print("== 1. Idle, ESP off (fail-safe) ==")
    for vbus in (15, 20, 24):
        an = ("op\nlet vbus_ = v(busa,busb)\nlet vcc_ = v(vcc)\nlet ref_ = v(ref)\nlet qref_ = v(qref)\n"
              "let ntxe_ = v(ntxe)\nlet o1_ = v(o1)\nlet rx_ = v(rx,gnde)\nlet ibus_ma = -i(Vm)*1000\n"
              "print vbus_ vcc_ ref_ qref_ ntxe_ o1_ rx_ ibus_ma")
        for gp in ("off", "pullup"):
            v, _ = run(build(dict(vsup=f"DC {vbus}"), an, gpio=gp), f"op{vbus}{gp}")
            drop = vbus - v["vbus_"]
            print(f"  bus {vbus} V, GPIO {gp:6}: bus={v['vbus_']:.2f} V (drop {drop*1000:.0f} mV), "
                  f"VCC_E={v['vcc_']:.2f}, REF={v['ref_']:.2f}, QREF={v['qref_']:.2f}, NTXE={v['ntxe_']:.3f}, "
                  f"Q1 base={v['o1_']:.2f}, RX={v['rx_']:.2f}, bus current={v['ibus_ma']:.2f} mA")
            check(f"bus free, ESP {gp}, {vbus} V", drop < 0.3 and v["o1_"] < 0.3, f"bus drop {drop*1000:.0f} mV")
            if gp == "off":
                check(f"VCC_E in 6.65..7.05 V at {vbus} V bus", 6.65 <= v["vcc_"] <= 7.05, f"{v['vcc_']:.2f} V")
                check(f"RX idle high at {vbus} V bus", v["rx_"] > 3.0, f"{v['rx_']:.2f} V")

    # 1b. Q2 and R2 dissipation at 24 V, U2 LED on (worst case: Y1B output low)
    an = ("save all @q2[ic]\nop\nlet pq2 = (v(vb)-v(vcc))*@q2[ic]\nlet pr2 = (v(vb)-v(nb))^2/" +
          VALUES["R2"].replace("k", "e3") + "\nprint pq2 pr2")
    v, _ = run(build(dict(vsup="DC 24", R6="1Meg"), an), "pq2")   # R6 1Meg forces Y1B low (RX LED on)
    print(f"  24 V bus, RX LED on: Q2 {v['pq2']*1000:.0f} mW, R2 {v['pr2']*1000:.0f} mW")
    check("Q2 under 150 mW (SOT-23 300 mW)", v["pq2"] < 0.15, f"{v['pq2']*1000:.0f} mW")
    check("R2 under 100 mW (0805 125 mW)", v["pr2"] < 0.1, f"{v['pr2']*1000:.0f} mW")

    # 2. RX threshold and hysteresis: slow ramp up/down of the bus --------------------------
    print("== 2. RX threshold (slow bus ramp 20 -> 8 -> 20 V) ==")
    an = ("tran 2u 40m\nlet vb_ = v(busa,busb)\n"
          "meas tran t_fall when v(rx,gnde)=1.65 fall=1\nmeas tran t_rise when v(rx,gnde)=1.65 rise=1\n"
          "meas tran vth_fall find vb_ at=t_fall\nmeas tran vth_rise find vb_ at=t_rise\n"
          "meas tran vcc_min min v(vcc)")
    v, _ = run(build(dict(vsup="PWL(0 20 1m 20 20m 8 39m 20 40m 20)"), an), "thr")
    print(f"  RX goes low below {v['vth_fall']:.2f} V, back high above {v['vth_rise']:.2f} V "
          f"(hysteresis {v['vth_rise']-v['vth_fall']:.2f} V); VCC_E min {v['vcc_min']:.2f} V at 8 V bus")
    check("RX threshold between 0 (9-12 V) and 1 (15-24 V)", 12.0 < v["vth_fall"] and v["vth_rise"] < 15.0,
          f"falls at {v['vth_fall']:.2f} V, rises at {v['vth_rise']:.2f} V")
    check("RX hysteresis 0.3..1.5 V", 0.3 < v["vth_rise"] - v["vth_fall"] < 1.5,
          f"{v['vth_rise']-v['vth_fall']:.2f} V")

    # 2b. RX threshold over component tolerances (VD3 2 %, resistors 1 %)
    corners = {
        "low": dict(dz75="DZ75L", R6=VALUES["R6"] + "*0.99", R7=VALUES["R7"] + "*1.01",
                    R8=VALUES["R8"] + "*1.01", R5=VALUES["R5"] + "*0.99", R3=VALUES["R3"] + "*0.99"),
        "high": dict(dz75="DZ75H", R6=VALUES["R6"] + "*1.01", R7=VALUES["R7"] + "*0.99",
                     R8=VALUES["R8"] + "*0.99", R5=VALUES["R5"] + "*1.01", R3=VALUES["R3"] + "*1.01"),
    }
    lo_f = hi_r = None
    for cname, prm in corners.items():
        prm = {k: ("{" + v + "}" if "*" in v else v) for k, v in prm.items()}
        prm = {k: v.replace("{2Meg", "{2e6").replace("k*", "e3*") for k, v in prm.items()}
        v, _ = run(build(dict(prm, vsup="PWL(0 20 1m 20 20m 8 39m 20 40m 20)"),
                         an.replace("meas tran vcc_min min v(vcc)", "")
                         + "\n", extra_load=".model DZ75L D(IS=1p N=1.2 RS=10 BV=7.23 IBV=1m CJO=100p)\n"
                         ".model DZ75H D(IS=1p N=1.2 RS=10 BV=7.53 IBV=1m CJO=100p)"), "thr" + cname)
        print(f"  {cname} corner: RX low below {v['vth_fall']:.2f} V, high above {v['vth_rise']:.2f} V")
        if cname == "low":
            lo_f = v["vth_fall"]
        else:
            hi_r = v["vth_rise"]
    check("RX threshold stays in 12..15 V over tolerances", lo_f > 12.0 and hi_r < 15.0,
          f"{lo_f:.2f} .. {hi_r:.2f} V")

    # 3. TX: send bytes, worst cases ---------------------------------------------------------
    print("== 3. Transmit (ESP sends 0x00 0x55 0xFF, inverted TX pin) ==")
    pwl, bits, t0, t_end = uart_pwl([0x00, 0x55, 0xFF])
    an_tx = (f"tran 0.5u {t_end:.6g}\nlet vb_ = v(busa,busb)\n"
             "meas tran vlow_min min vb_\n"
             f"meas tran vlow_mid find vb_ at={t0 + 4.5*BIT:.6g}\n"
             "meas tran vhigh_max max vb_\n"
             # first byte 0x00: start + 8 zeros = 9 bit times low
             "meas tran tb_f when vb_=15 fall=1\nmeas tran tb_r when vb_=15 rise=1\n"
             "meas tran trx_f when v(rx,gnde)=1.65 fall=1\nmeas tran trx_r when v(rx,gnde)=1.65 rise=1\n"
             # 0x55: start(0) 1 0 1 0 1 0 1 0 stop -> single 0 bits; take the 2nd byte's start bit
             f"meas tran t55_f when vb_=15 fall=2\nmeas tran t55_r when vb_=15 rise=2\n"
             "meas tran vcc_min min v(vcc)\nmeas tran iq1_max max i(Vm)\nmeas tran ivsup_min min i(Vm)\n"
             "let w0 = tb_r-tb_f\nlet w55 = t55_r-t55_f\nlet wrx = trx_r-trx_f\nlet dly_f = tb_f-"
             f"{t0:.6g}\nlet dly_r = tb_r-{t0 + 9*BIT:.6g}\n"
             "print w0 w55 wrx dly_f dly_r")
    for label, prm in [
        ("typical: 20 V, CTR 300 %", dict()),
        ("low bus 15 V", dict(vsup="DC 15")),
        ("high bus 24 V, strong supply (100 mA limit)", dict(vsup="DC 24", ilim="100m")),
        ("weak opto CTR 100 %", dict(ctr1=1, ctr2=1)),
        ("strong opto CTR 400 %, 4x slower", dict(ctr1=4, ctr2=4, cs=4)),
    ]:
        vdc = float(prm.get("vsup", "DC 20").split()[1])
        lvl = (vdc - 1.0 + 9.8) / 2
        vals, _ = run(build(prm, an_tx.replace("vb_=15", f"vb_={lvl:.2f}"), gpio=gpio_driver("pwl", pwl)), "tx")
        ibus = -vals["ivsup_min"] * 1000
        err9 = (vals["w0"] - 9 * BIT) * 1e6
        err1 = (vals["w55"] - BIT) * 1e6
        print(f"  {label}: bus low {vals['vlow_mid']:.2f} V, 9-bit low {vals['w0']*1e6:.1f} us "
              f"(error {err9:+.1f} us), single 0 bit {vals['w55']*1e6:.1f} us (error {err1:+.1f} us), "
              f"turn-on delay {vals['dly_f']*1e6:.1f} us, turn-off delay {vals['dly_r']*1e6:.1f} us, "
              f"own echo on RX {vals['wrx']*1e6:.1f} us, peak bus current {ibus:.1f} mA, "
              f"VCC_E min {vals['vcc_min']:.2f} V")
        check(f"TX 0 level 9-12 V ({label})", 9.0 <= vals["vlow_mid"] <= 12.0, f"{vals['vlow_mid']:.2f} V")
        lim = 100 if "slower" in label else 25
        check(f"TX 0-bit stretch < {lim} us ({label})", abs(err1) < lim and abs(err9) < lim,
              f"{err1:+.1f} / {err9:+.1f} us")
    if plots:
        an_plot = (f"tran 0.5u {t_end:.6g}\nwrdata {plots}/tx.dat v(busa,busb) v(tx,gnde) v(rx,gnde) v(vcc)")
        run(build({}, an_plot, gpio=gpio_driver("pwl", pwl)), "txplot")

    # 4. RX: another device sends -----------------------------------------------------------
    print("== 4. Receive (another device sends 0x00 0x55, bus 20 V / 10 V, 3 us edges) ==")
    for label, hi, lo, prm in [
        ("typical 20/10 V", 20, 10, {}),
        ("worst 15/12 V (edge of spec)", 15, 12, {}),
        ("24/9 V, CTR 100 %", 24, 9, dict(ctr2=1)),
        ("20/10 V, CTR 400 %, 4x slower", 20, 10, dict(ctr2=4, cs=4)),
    ]:
        bpwl, bits, t0, t_end = bus_pwl([0x00, 0x55], hi, lo)
        an = (f"tran 0.5u {t_end:.6g}\n"
              "meas tran trx_f when v(rx,gnde)=1.65 fall=1\nmeas tran trx_r when v(rx,gnde)=1.65 rise=1\n"
              "meas tran t2_f when v(rx,gnde)=1.65 fall=2\nmeas tran t2_r when v(rx,gnde)=1.65 rise=2\n"
              "meas tran rx_lo min v(rx,gnde)\n"
              "let w9 = trx_r-trx_f\nlet w1 = t2_r-t2_f\nprint w9 w1")
        vals, _ = run(build(dict(prm, vsup=f"PWL({bpwl})"), an, gpio="low"), "rx")
        if "w9" not in vals or "w1" not in vals:
            print(f"  {label}: RX did not follow the bus (RX min {vals.get('rx_lo', float('nan')):.2f} V)")
            check(f"RX decodes ({label})", False, "RX did not switch")
            continue
        e9 = (vals["w9"] - 9 * BIT) * 1e6
        e1 = (vals["w1"] - BIT) * 1e6
        print(f"  {label}: RX low {vals['rx_lo']:.2f} V, 9-bit low {vals['w9']*1e6:.1f} us ({e9:+.1f}), "
              f"single 0 bit {vals['w1']*1e6:.1f} us ({e1:+.1f})")
        lim = 100 if "slower" in label else 40
        check(f"RX decodes, stretch < {lim} us ({label})", vals["rx_lo"] < 0.5 and abs(e1) < lim and abs(e9) < lim,
              f"RX low {vals['rx_lo']:.2f} V, errors {e1:+.1f} / {e9:+.1f} us")
        if plots and label.startswith("typical"):
            run(build(dict(prm, vsup=f"PWL({bpwl})"),
                      f"tran 0.5u {t_end:.6g}\nwrdata {plots}/rx.dat v(busa,busb) v(rx,gnde) v(nrx) v(ref)",
                      gpio="low"), "rxplot")

    # 5. Fail-safe while sending: ESP stuck high would hold the bus --------------------------
    print("== 5. Stuck TX (pin stuck high = would hold the bus low) ==")
    v, _ = run(build({}, "op\nlet vbus_ = v(busa,busb)\nlet ivd2 = -i(Vm)\nlet pvd2 = (v(vb)-v(q1c))*(-i(Vm))\n"
                     "print vbus_ ivd2 pvd2", gpio=gpio_driver("high")), "stuck")
    print(f"  bus {v['vbus_']:.2f} V, current {v['ivd2']*1000:.1f} mA, VD2 dissipation {v['pvd2']*1000:.0f} mW "
          f"(50 mA supply limit)")
    check("VD2 within 1 W if TX gets stuck (50 mA supply)", v["pvd2"] < 0.8, f"{v['pvd2']*1000:.0f} mW")
    v, _ = run(build(dict(ilim="100m"), "op\nlet pvd2 = (v(vb)-v(q1c))*(-i(Vm))\nprint pvd2",
                     gpio=gpio_driver("high")), "stuck2")
    print(f"  with a 100 mA supply limit: VD2 dissipation {v['pvd2']*1000:.0f} mW")
    check("VD2 within 1 W if TX gets stuck (100 mA supply)", v["pvd2"] < 1.0, f"{v['pvd2']*1000:.0f} mW")

    # ---- summary ---------------------------------------------------------------------------
    print("\n== Summary ==")
    bad = 0
    for name, ok, detail in results:
        print(f"  {'PASS' if ok else 'FAIL'}  {name}: {detail}")
        bad += not ok
    print(f"\n{len(results) - bad}/{len(results)} checks passed")
    for f in os.listdir(HERE):
        if f.startswith("_") and f.endswith(".cir"):
            os.remove(os.path.join(HERE, f))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
