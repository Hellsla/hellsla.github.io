VERDICT: PASS
CONTENT-HASH: d20e7fbb1260c802
SCOPE: delta added-exercise from f341f3b768cc86fe base 267855b7335a

## Blocking

## Polish

## Checked
- Delta: only fy8-10-L2-10 added (order of magnitude, the mass equivalent of a 60 W lamp's yearly energy); the other exercises were not re-reviewed.
- Physics: E = Pt and E = mc² give m = Pt/c². This is mass–energy equivalence (FY8 central contents). The task frames the result as "the energy used given as a mass", which leaves no wrong picture of where the mass is.
- Recomputed with my own script: E = 1.89e9 J and m = 2.10e-8 kg, so the order of magnitude is 10^-8 (mantissa 2.1 < 3). For 55–65 W the mass is 1.93e-8 to 2.28e-8 kg, the same decade. 20 µg is about one sand grain of radius 0.125 mm (2.2e-8 kg), so the comparison holds.
- Exactly one correct choice. The distractor numbers are right: hours treated as seconds gives 5.8e-12 (10^-11); E/c gives 6.3 (10^1) with the unit kg·m/s, which is correct; Ec² gives 1.7e26 (10^26).
- Solution: symbols first, the year in seconds stated, the substitution carries units, and the reasonableness check is a real one.
- answers.py `_oom_fy8_10_L2_10` asserts pass (python -I).
- Hash d20e7fbb1260c802 at the start and at the end.
