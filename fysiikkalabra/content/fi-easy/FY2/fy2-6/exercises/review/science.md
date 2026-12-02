VERDICT: PASS
CONTENT-HASH: 7bfa9d44cb725117

## Blocking

## Polish
- solutions.md:446 L2-08 Järkevyys — "noin 1400:aa voimalaa … tuhansien voimaloiden suuruusluokkaa": 1400 is about a thousand, not thousands — "noin tuhannen voimalan suuruusluokkaa" (C, still open from my previous report, not in this diff).

## Checked
- Hash 7bfa9d44cb725117 identical at start and end.
- Recomputed in one script with my own formulas: L2-02 t = E/P = 14·10⁹ kWh : 1,6·10⁶ kW = 8750 h → 8800 h (two figures, from 14 TWh and 1,6 GW); stored 8800 and answers.py round(…, -2) = 8800 agree; ±2 % still accepts the unrounded 8750 (0,57 % off).
- L2-02 solution (unchanged) already shows 8750 h → 8800 h with the two-figure reason, and its check against the 8760 h year is right.
- L3-02 check: 0,90 · 600 MW · 8760 h = 4,73 TWh, 0,33 · 600 MW · 8760 h = 1,73 TWh, ratio 2,727 → 2,7; the check now lands on the answer (my earlier polish item closed).
- L2-09 (was L1-09), content unchanged: 0,33 · 3000 kW · 8760 h : 5000 kWh = 1734 → nearest option 2000, exactly one correct; distractors 2 (MWh slip, 1,7), 200 (3,3 % slip, 173) and 5000 (rated power, 5256) and their feedback right.
- L2-10 (was L1-10), content unchanged: m = Pt/H = 2,0 MW · 3600 s : 10 MJ/kg = 720 kg; answers.py agrees.
- The level move fits the level definitions: both need two steps or a conversion (kW·h → kWh → houses; MW·h → MJ with a table look-up). Counts now 8/10/5 = 23, above the 5/4/3 and 20 minimums; every id's prefix matches its level array; no L1-09/L1-10 left in exercises.json, solutions.md or answers.py.
- Every numeric answer in exercises.json lies within its tolerance of answers.py; answers.py has no key without an exercise.
