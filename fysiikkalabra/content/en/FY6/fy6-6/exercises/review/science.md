VERDICT: PASS
CONTENT-HASH: 37f99b3c5d55a394

## Blocking

## Polish
- content/en/FY6/fy6-6/exercises/solutions.md:259, L2-09 — "three significant figures, because the values of the steps are read exactly" (carried) — two figures, 7.8 · 10² kJ, fit the durations.
- content/en/FY6/fy6-6/exercises/exercises.json, L2-04, mistake 0.2983 — the hint mentions a current the task does not give — keep only "when the power is in watts".

## Checked
- Judged: the diff since the last PASS, in the context of its tasks; unchanged solutions were not read again.
- The reworded principle of the charger task: joules of electrical energy transformed per coulomb passing, times coulombs per second, is the power P = UI; right for any component. 5.0 V · 2.4 A = 12 W.
- All 16 mistake values recomputed from the task texts; each is the error its hint names (for example 8.679 = U : R, 4 Ω = the parallel pair, 1200 kJ = axis times as durations, 28.57 W = the whole series circuit).
- The keys of those tasks recomputed: 1.88 W, 1.996 kW, 5.0 Ω, 7.2 W, 3.2 W, 17.9 K, 780 kJ, 20.4 W, 287.5 Ω, 12 Ω.
- L2-03: √250 V = 15.81 V, rounded down to 15 V (0.225 W); 16 V would give 0.256 W, over the limit. Accepted 14.94–15.86 V takes 15 and 15.8 and rejects 16; answers.py gives the same 15.4.
- Content hash the same at the start and the end.
