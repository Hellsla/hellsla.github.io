VERDICT: PASS
CONTENT-HASH: 55f156f413f047d5

## Blocking

## Polish
- exercises.json:8 and :325 (L1-01, L3-03) — dividing by the observed wavelength gives 0.0487 and 126 Mpc; both are now not accepted, but they fall in the 2–5 % band and get "Lähellä – tarkista pyöristys", which points to rounding and not to the wrong wavelength — accept, or choose a larger shift later.
- solutions.md:513 (L3-06 b) — still two precisions, 4.2·10² Mpc and about 416 Mpc — keep the first.

## Checked
- Delta review: L1-01 and L3-03 (data, answers, solutions, answers.py lines) and the new mistake hints of L2-03, L3-01 and L3-05. Unchanged tasks stand on the earlier PASS.
- L1-01 recomputed: 24.9 nm / 486.1 nm = 0.05122, shown 0.0512; three figures from 24.9 nm. The check text (about 25 nm, about 5 %) is right. Matches row 12 of the approved list.
- L3-03 recomputed: z = 19.9/656.3 = 0.030322, v = 9090.5 km/s, d = 129.86 Mpc, shown 1.30·10² Mpc; H0 = 70.0 and 19.9 nm both have three figures. The other two lines give 130.3 and 130.4 Mpc, the same answer. Matches row 13.
- z is about 0.03 and 0.05, below the lesson's limit of about 0.1 for v = cz.
- Answer check run with `flJudge`: 0.0512, 0.05122, 129.9, 130 and 130.4 accepted; 0.0487 and 126 are not.
- Mistake values recomputed: 0.00117 eV (photon now), 1.064e-6 eV (divided by 1100), 12.5 % (neutrons only), 8.175 K (z used as the stretch). Each hint names its error.
- All 19 numeric answers agree with answers.py within tolerance.
- Hash the same at the start and at the end.
