VERDICT: FAIL
CONTENT-HASH: 570893d762371f20

## Blocking
- exercises/exercises.json:308 (L2-08, first reason's feedback) — B: "sama energia tarvitaan, kun ydin hajotetaan osiin" holds only for splitting into separate nucleons. The option's "osiin" means the product nuclei: C-12 → 3 He-4 needs 7,3 MeV, not 92 MeV, and U-235 fission releases energy, as the next feedback says. Fix: "…kun ydin hajotetaan erillisiksi nukleoneiksi." Same condition at exercises/solutions.md:520.
- exercises/solutions.md:424 (L1-08) — A: "kolme merkitsevää numeroa kuten muuntokertoimessa", but 1,602 has four. Fix: "kuten energiassa 200 MeV".
- exercises/solutions.md:143 (L2-01) and :339 (L3-01) — A: "kaksi merkitsevää numeroa kuten tehossa 4300 MW" breaks the guardrail that a rated value's trailing zeros are significant (four here). L2-01's stored answer is 1,51 kg, its solution says 1,5 kg. Fix: 1,51 kg; L3-01 4,53 kg, three figures as in 200 MeV (also exercises.json).

## Polish
- exercises/solutions.md:601 (L2-09) — 160 MeV is "satojen miljoonien", not "miljoonien", electronvolts in order of magnitude.
- exercises/exercises.json:434 (L3-06) — a fission product with a 5 h half-life has decayed long before the fuel reaches interim storage; say "tuore näyte" or drop the storage.
- Figure fy8-11/sidosenergia-luku — the description gives no readings, so L2-09 cannot be done without seeing it; add a few points other than A = 100 and 200.
- answers.py:30 — the comment says 8,95e37; the value is 8,94e37.
- exercises/exercises.json:351 — "vetyytimestä" → "vety-ytimestä".

## Checked
- Read the whole packet; hash the same at start and end.
- All 19 numeric answers recomputed from the task texts with own formulas in one script: all within tolerance.
- L3-04 own least squares: slope −0,02285 1/a, A0 = 30 060 TBq/t, T½ = 30,3 a, 249,7 a.
- L3-05: 1536 MW, 1029 MW, 543 kg, 1,54·10⁶ t, ratio 2,8·10⁶.
- L2-08: 12 · (7,074 − 7,680) = −7,27 MeV; the atomic masses give the same.
- Mistake values 9000, 387,4, 1,746e-5 and 241 match the errors their feedback means.
- Choice tasks: exactly one correct option each.
- Both graphs rendered (without LaTeX labels): 7,9 and 8,7 MeV, and 360 kBq at 5,0 h, can be read.
