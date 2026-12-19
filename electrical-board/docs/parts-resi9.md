# Parts list: Schneider Electric Resi9

The plan from the [README](../README.md), mostly in Schneider's home range (Resi9). The Resi9 main switch and surge protector are discontinued, so those two come from Schneider's Acti9 range; they sit on the same DIN rail. Each reference links to Schneider's own product page (checked Dec 2026). **Confirm each one with the shop or the installer before ordering**: Resi9 has many near-identical references.

Quantities for the RCBOs are a first guess. Fix them after mapping the circuits, and only after the installer has checked each cable: an old 1.5 mm² cable may only be good for 10 A.

## How to read a Resi9 RCBO reference

| Reference | Meaning |
|---|---|
| R9D**X**016xx | **18 mm (1 module)**, 1P+N, **B curve**, type A, 30 mA, 6 kA. This is the one to buy |
| R9D016xx | Same, but **36 mm (2 modules)**, and discontinued (2021). Won't fit 13 circuits in the 260 mm board |
| R9D066xx | 18 mm, but **C curve** |
| R9D556xx | 36 mm, C curve |
| last two digits | Rating in A: 10, 13, 16 … |

The two products compared earlier: the narrow one is an 18 mm **C10**, the wide one is **R9D01610**, a 36 mm B10 (type A).

## List

| Qty | Reference | What | Width | For |
|---|---|---|---|---|
| 1 | [A9S65463](https://www.se.com/be/en/product/A9S65463) (Acti9 iSW) | Main switch (hovedafbryder), 4P, 63 A | 4 mod. | Whole house off in one place. Replaces the Resi9 R9S64463, discontinued Sept 2025 |
| 1 | [A9L16297](https://www.se.com/ie/en/product/A9L16297) (Acti9 iQuick PRD20r) | SPD type 2, 3P+N, 20 kA, **built-in breaker** (no separate backup) and a contact that signals a worn cartridge | check (~5 mod.) | Surge protection. [A9L16294](https://www.se.com/ie/en/product/A9L16294) (PRD40r, 40 kA) if the house is fed by overhead lines. Or the discontinued Resi9 R9L16710 if still in stock (below). Installer confirms TT/TN and the wiring |
| ~5 | [R9DX01610](https://www.se.com/de/de/product/R9DX01610) | RCBO 1P+N **B10**, type A, 30 mA, 18 mm | 1 mod. each | Lights, gas boiler pump (on its own), Disp, old 10 A cables |
| ~6 | R9DX01613 | RCBO 1P+N **B13**, type A, 30 mA, 18 mm | 1 mod. each | Socket circuits on 1.5 mm² cable. **No Schneider product page found**, only an approval document and a shop listing. If the shop can't get it, use R9DX01610 or R9DX01616 as each cable allows |
| 2 | [R9DX01616](https://www.se.com/nl/en/product/R9DX01616) | RCBO 1P+N **B16**, type A, 30 mA, 18 mm | 1 mod. each | Washing machine, dishwasher, **only on 2.5 mm² cable** |
| 1 | [R9D54716](https://www.se.com/nl/en/product/R9D54716) | RCBO 3P+N **B16**, type A, 30 mA | 5 mod. (90 mm) | Stove/oven. Replaces the Legrand C16 |
| — | *(keep)* | Legrand TX3 C32 4P | 4 mod. | Heat pump → attic sub-board. Not touched |
| 1 set | Resi9 comb busbar, 3-phase, for 18 mm 1P+N RCBOs | Ask the shop for the reference matching R9DX | — | Spreads the circuits over L1/L2/L3 |
| — | N and PE terminal bars, blanking strips, circuit labels | — | — | |
| (1) | Enclosure, 3 rows × 12 modules, ≈ 260 × 460 mm front | Ask the installer: reuse the cabinet with new DIN rails, or a new one | — | |

**Alternative SPD: [R9L16710](https://www.se.com/pt/pt/product/R9L16710)** (Resi9, type 2, 3P+N, Imax 10 kA, built-in disconnector, 5 mod. / 90 mm). Discontinued July 2026, but still meets IEC/EN 61643-11 and is fine to install if a shop has new stock. 10 kA is enough for a house on underground cable; prefer the 20 kA A9L16297 for overhead lines. It has no replaceable cartridge: at end of life the whole unit is replaced, by any 3P+N DIN-rail SPD.

More on the 18 mm RCBOs: [Schneider's Resi9 RCBO launch page](https://www.se.com/de/de/work/products/product-launch/resi9-rcbo/).

## Space check (3 rows × ~12 modules ≈ 36)

| Part | Modules |
|---|---|
| Main switch A9S65463 | 4 |
| SPD A9L16297 | ~5 |
| 13 × RCBO R9DX | 13 |
| Stove RCBO R9D54716 | 5 |
| Heat pump C32 (kept) | 4 |
| **Total** | **~31 of ~36** |

That leaves about 5 modules spare, for the unknown bottom fuses (MAN./AUT.) or future circuits (EV charger, more sockets).

## Where to buy

Lemvigh-Müller (lemu.dk) and Solar stock Resi9 and Acti9 but mostly sell to installers. AO.dk, Elsalg.dk and Lavprisel sell to private buyers. Many installers prefer to supply the parts themselves; ask when getting quotes.
