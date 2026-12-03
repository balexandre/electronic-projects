# Simulation

ngspice simulation of the front-end in [../docs/schematic.svg](../docs/schematic.svg), to check the values before building or ordering a board.

```bash
cd ebus-adapter/sim
docker build -t ngspice-local .          # once: Alpine + ngspice
python3 sim.py                           # 33 checks, prints PASS/FAIL
python3 sim.py --board v22               # same with the v2.2 board's MMBT2222A transistors
python3 sim.py --original                # same checks with r00tat's v2 values
python3 sim.py --plots out && python3 plot.py out ../docs/waveforms.svg
python3 sweep.py tx                      # resistor sweeps: tx, rx, thr
```

| File | What |
|---|---|
| `models.lib` | Diode, zener, BC337, MMBT2222A, PC817 (fitted to the datasheet's 4 µs / 3 µs switching test) and a behavioural LM393 half |
| `sim.py` | The circuit (values in `VALUES` at the top) and the test cases |
| `sweep.py` | The sweeps used to choose R1, R12 and R6 |
| `plot.py` | Draws `../docs/waveforms.svg` |

What it models: the bus as a regulated 15–24 V supply with a 50 mA (or 100 mA) current limit and 10 nF of cable, other devices pulling it to 9–12 V, the ESP's GPIO, the optocouplers from CTR 70 % to 400 %, and a 4× slower optocoupler as a pessimistic case. VD3 at ±2 % and the resistors at ±1 % for the RX threshold.

What it doesn't: the LM393's input common-mode limit (one input of Y1A goes above Vcc − 1.5 V when U1 is on, which the LM393 tolerates as long as the other input stays in range, as QREF does), temperature, and the exact timing of real optocouplers. The timing numbers are estimates, so still measure the 0-bit width with a scope at bring-up.
