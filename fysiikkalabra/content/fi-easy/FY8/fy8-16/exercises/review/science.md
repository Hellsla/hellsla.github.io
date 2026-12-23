VERDICT: PASS
CONTENT-HASH: 733a2bf0c142fe0b

## Blocking

## Polish
- exercises.json:8 and :325 (L1-01, L3-03) — dividing by the observed wavelength gives 0.0487 and 126 Mpc; both are now not accepted, but they fall in the 2–5 % band and get "Lähellä", which points to rounding and not to the wrong wavelength — accept, or choose a larger shift later.
- solutions.md:517 (L3-06 b) — still two precisions, 4.2·10² Mpc and about 416 Mpc — keep the first.

## Checked
- Delta review: L1-01 and L3-03 (data, answers, solutions, answers.py lines), the new mistake hints of L2-03, L3-01 and L3-05, and the source named for H0 = 67.4. Unchanged tasks stand on the earlier PASS.
- L1-01 recomputed: 24.9 nm / 486.1 nm = 0.05122, shown 0.0512; three figures from 24.9 nm; "noin 25 nm" and "noin viisi prosenttia" are right. Matches row 12 of the approved list.
- L3-03 recomputed: z = 0.030322, v = 9090.5 km/s, d = 129.86 Mpc, shown 1.30·10² Mpc; H0 = 70.0 and 19.9 nm both have three figures. The other two lines give 130.3 and 130.4 Mpc. Matches row 13.
- Answer check run with `flJudge`: 0.0512, 0.05122, 129.9, 130 and 130.4 accepted; 0.0487 and 126 are not.
- Mistake values recomputed: 0.00117 eV, 1.064e-6 eV, 12.5 % and 8.175 K. The simpler hints name the right errors.
- Planck Collaboration 2018 is the right source for 67.4 km/s/Mpc; the task's data did not change.
- All 19 numeric answers agree with answers.py within tolerance.
- Hash the same at the start and at the end.
