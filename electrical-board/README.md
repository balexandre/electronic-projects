# Electrical Board

The plan to modernise the house's main distribution board (gruppetavle, 3-phase). Today most circuits use screw fuses (Diazed) behind two old 30 mA earth-leakage breakers. The goal: breakers instead of fuses, a modern RCD on every circuit, a main switch and surge protection.

Not electronics, but it lives here so it isn't in a repo of its own.

**Not a DIY job.** In Denmark the DIY rules (lægmandsreglerne, Sikkerhedsstyrelsen) allow changing sockets, switches and fuses, but not working inside the board. An **autoriseret elinstallatør** does the work; this page is the plan and the parts list to agree on with them.

## Status

| Step | State |
|---|---|
| Photo of the current board | ✅ Dec 2026 ([photo](docs/photos/board-before.webp)) |
| Draft plan and parts list (below) | ✅ Dec 2026 |
| Map every circuit: switch off one at a time, note what goes dark | ⬜ |
| Fix the parts list to one brand, with part numbers | ✅ Schneider Resi9 ([parts list](docs/parts-resi9.md)); quantities after mapping |
| 2–3 quotes from an autoriseret elinstallatør (ask if they accept my parts) | ⬜ |
| Installation | ⬜ |
| Get the installer's dokumentation/verifikation | ⬜ |

## Where things are

- [docs/parts-resi9.md](docs/parts-resi9.md): the parts list with Schneider Resi9 references and links (main switch and SPD from Acti9, as the Resi9 ones are discontinued)
- [docs/photos/](docs/photos/): the board before the change

## The board today

![Current board](docs/photos/board-before.webp)

| Row | What's there | Plan |
|---|---|---|
| Top | Legrand RX3 C16, 4-pole: **Komfur/ovn** | Keep, add 30 mA RCD protection |
| Top | 3 screw fuses: **Opvaskemaskine 10A, Vaskemaskine** | Breakers (RCBOs) |
| Top | Legrand TX3 C32, 4-pole: **Varmepumpe** (max 32A) | **Leave as is.** Added 2 years ago, feeds its own sub-board in the attic |
| Middle | 3 × 3 screw fuses: Disp, Gasfyr pumpe, Stik stue, Max 10A | Breakers (RCBOs) |
| Third | AEG RCD 40A 4P 30 mA + LK NES "HFI-afbryder" 40A | Remove. HFI is outdated, and the AEG is likely type AC |
| Third | 2 single fuses: **Lys 10A, Køkken** | Breakers (RCBOs) |
| Bottom | 3 fuses and a MAN./AUT. area | Unknown: main fuses, a sub-board feed or a relay. Installer to identify |

Roughly 12–14 single-phase circuits plus the stove. Several labels are crossed out or vague, so map the circuits before buying.

## Plan: one RCBO per circuit

An RCBO (kombiafbryder: breaker + 30 mA RCD in one) on every circuit, so a fault turns off only that circuit.

| Qty | Part | Notes |
|---|---|---|
| 1 | Main switch (hovedafbryder) 4P 63A | Whole house off in one place |
| 1 | Surge protection (SPD) type 2 or type 1+2, 3P+N | DS/HD 60364-4-443. Danish homes are mostly TT, which needs a "3+1" SPD; installer confirms the earthing system |
| ~12 | RCBO 1P+N, 30 mA, **type A** | B10 lights, B13 sockets, B16 washer/dishwasher, **only if the cable allows it** (1.5 mm² → 13A max, 2.5 mm² → 16A). Old cables may only be good for 10A |
| 1 | RCBO B10 for the gas boiler pump, on its own | A fault elsewhere never stops the heating |
| 1 | Stove: 3P+N RCBO 16A type A, or 4P RCD 25/40A 30 mA type A in front of the existing C16 | |
| — | 3-phase busbars, N and PE terminal bars, blanking covers, labels | Same brand as the breakers |
| (1) | New enclosure in the same footprint (current front panel **260 × 460 mm**): about 12 modules per row, 3 rows | Likely easier than reusing the old fuse backplate |

The heat pump circuit (C32) and its attic sub-board stay untouched.

**Space.** 260 mm wide leaves about 12 DIN modules (18 mm each) per row, so 3 rows give roughly 36 modules. What has to fit:

| Part | Modules |
|---|---|
| Main switch 4P | 4 |
| SPD 3+1 | ~5 |
| ~13 RCBOs, **compact 1-module** (e.g. Schneider Resi9 R9DX, Hager ADA) | 13 |
| Stove 3P+N RCBO | 5 |
| Heat pump C32 4P (kept) | 4 |
| **Total** | **~31 of ~36** |

Standard 2-module RCBOs would need ~42 modules and **won't fit**, so buy the 1-module kind, or go to a 4-row enclosure if the wall has room below or beside the board.

Brands sold in Denmark: Schneider/LK (Resi9 / Acti9), Hager, ABB, Eaton, Legrand. Pick one, so the busbars fit. Shops that sell to private buyers: AO.dk, Elsalg.dk, Lavprisel.

**Cheaper alternative:** 3–4 × 4P 40A 30 mA type A RCDs, each in front of 3–5 ordinary breakers, spread over the phases. One fault then turns off several circuits; keep the boiler pump and the fridge/freezer on different RCDs.

**Optional:** AFDD (arc fault detection), not required in Denmark, worth it for bedrooms or old wiring. Never buy type AC RCDs.

## Rough cost (DKK, 2026)

| Item | DKK |
|---|---|
| ~13 RCBOs at 250–500 | 4,000–6,000 |
| SPD | 800–2,000 |
| Main switch | 300–600 |
| Enclosure, busbars, accessories | 1,000–2,500 |
| Labour | 5,000–12,000 |
| **Total** | **~11,000–23,000** |
