VERDICT: PASS
CONTENT-HASH: 7ceb0da34ff1d769

## Blocking

## Polish
- solutions.md (fy3-k6, Hyväksytään myös): a melting time of 7 min is accepted and gives about 290 kJ/kg, but the answer field's tolerance (6 % of 316) starts at 297 kJ/kg, so the automatic check would reject it; widen the tolerance to 0,09 or accept 7,2–8 min.
- solutions.md (fy3-k7 d): ΔU stands for the change of the U-value, while the same exam uses ΔU for the change of internal energy; write the difference out.

## Checked
- All seven tasks, solutions, rubrics and answers.py read; every number recomputed in one script with my own formulas, and all agree.
- k1: each item has exactly one correct option (4,05 N, 160 J, 10 m, 7 %, 6,8 times longer boiling); the distractors are wrong for the reasons given.
- k2: least-squares line gives −273,4 °C, the read points −273 °C, with the 2,0 mm offset −282 °C.
- k3: 130,4 kPa, 0,0535 mol, 5,12 cm, 26,7 J, 66 J; the given 93 J agrees with a diatomic ideal gas.
- k4: 20,06 + 399,6 + 502,8 = 922 kJ, 47,7 %, range 45,6–50,1 %, snow 252 kJ; the terms now add up.
- k5: 15,1 cm; ρgh = 325,2 kPa for 35,0 m, so p = 324,8 ≈ 325 kPa; limit 51,8 m, rounded down for safety. Three figures now follow from the given data.
- k6: lines meet at 7,61 min, 277 W, 456 s, 316 kJ/kg, −5 %; every error source named does lower the result.
- k7: 2420 W, 20,3 and 6,78 MWh, 748 kWh, 112 €, 80 years, 284 and 296 kg of CO₂.
- Points: 20 + 4 · 15 + 2 · 20 = 120, and 70 for the chosen set; rubrics ask only what the tasks ask; scope is FY3; invented data are labelled as such.
- practice.py check passes; hash the same at the start and the end.
