VERDICT: PASS
CONTENT-HASH: 06f7ceccc42b525e

## Blocking

## Polish
- content/en/FY2/fy2-7/exercises/solutions.md (fy2-7-L2-11, Reasonableness) — carried: "a year takes tens of gigajoules", but the result is 16 GJ (range 7.9–28 GJ). — "about ten to thirty gigajoules" (C).

## Checked
- Hash 06f7ceccc42b525e at the start and the end. Delta judged: L1-09, L2-09, L2-11, L3-04.
- L1-09: 0.040 · 500 kWh = 20 kWh = 72 MJ. L2-09: (0.09 - 0.04) · 250 MWh = 12.5 MWh. Both agree with answers.py.
- L3-04: savings 6000, 3600 and 4500 kWh; 6.0 MWh / 0.910 = 6.59 MWh. "Roof (top-floor ceiling)" is the same in the task, table and solution; 1.5 kW and 60 % are unchanged. No "upper floor" is left.
- E_in is now E_sent in L1-09 and L2-09, the symbol L3-04 uses. The formulas stay right and no E_in is left.
- L2-11: 0.5 kW · 8760 h = 4380 kWh = 1.58·10^10 J; extremes 7.9·10^9 and 2.84·10^10 J, same order of magnitude. "Large flat" suits 4380 kWh without electric heating, and the solution says the same.
- L2-11 feedback: 1 kWh is the energy used at 1 kW in one hour, 3.6·10^6 J. This corrects the earlier wording, which called 1 kWh a power.
- The figure fy2-7/sankey gives 4 % and 9 %, as L2-09 needs.
