VERDICT: FAIL
CONTENT-HASH: 4ce6e5e6996cab77

## Blocking
- content/en/FY2/fy2-5/exercises/solutions.md:291 ff. (fy2-5-L1-10) — the solution has no **Reasonableness:** step (CLAUDE.md lesson form 7, item 7; NOTES §3). The extremes calculation in "Closer calculation" shows the order of magnitude is robust, not that the result is physically reasonable; every other added order-of-magnitude solution in FY2 has both. — Add a **Reasonableness:** paragraph after the answer: move the extremes sentence there and add a physical check, e.g. $1.6\cdot10^{3}\,\text{MJ} \approx 450\,\text{kWh}$, or: at about $6\,\textsf{l}$ per $100\,\text{km}$ a full tank drives roughly $800\,\text{km}$, so the car uses about $200\,\text{MJ}$ per $100\,\text{km}$, a sensible value.

## Polish
- solutions.md (fy2-5-L1-10 head estimate) — "$H \approx 40$" rounds 43.4 down while the correct option's feedback also says 40; fine, but "$40 \cdot 40 = 1600$" then matches the exact $1627.5$ only by chance of two roundings. Optional (C).

## Checked
- Hash 4ce6e5e6996cab77 at the start and the end. Delta judged: fy2-5-L1-10 only.
- Recomputed with E = Hρ V: 50 l × 0.75 kg/l × 43.4 MJ/kg = 1627.5 MJ; extremes 1250 and 2031 MJ; all 10^3 MJ; agrees with answers.py and the key.
- Distractors: 5 l 163 MJ → 10^2; 500 l 1.63e4 MJ → 10^4; mass in grams 1.63e6 MJ → 10^6. Each feedback correct; exactly one option correct.
- m = ρV is FY1 prerequisite (allowed); H = 43.4 MJ/kg is MAFY's petrol LHV; density 0.75 kg/l and a 50 l tank are realistic.
- Inside FY2 scope (E = Hm).
