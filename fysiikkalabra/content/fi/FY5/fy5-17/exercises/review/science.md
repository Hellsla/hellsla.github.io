VERDICT: FAIL
CONTENT-HASH: 371e706f5624759a

## Blocking
- **A** `exercises/exercises.json:393` (L3-02, answer 5.96 cm) — ±2 % accepts 5.84–6.08 cm. The obvious wrong method, one mean speed (1450 + 1580)/2 = 1515 m/s for the whole path, gives 6.06 cm and is marked correct, though the point of the task is to treat the two layers separately. — Ask for the thickness of the muscle layer: answer 1.96 cm, tolerance 0.02. The wrong ways then give 2.06 cm (mean speed), 2.16 cm (1540 m/s), 2.32 cm (all muscle) and 1.80 cm (all fat), all rejected. Update `exercises/solutions.md:123` and `answers.py` to match.

## Polish
None.

## Checked
- Read: the exercise packet; exercises, solutions and answers.py in full, the brief and plan with very long lines cut. The task-card captures were not opened.
- Every numeric answer recomputed by script from the task data with own formulas; all agree with the keys.
- No listed mistake value lies inside its task's window; L3-01 with a stationary bat gives 6.86 m against 6.92–7.20 m, and L1-09 with 1540 m/s gives 15.4 against 13.4–14.6.
- Echo tasks halve the path; L3-01 adds the bat's own motion during the echo.
- S−P delay tasks: distance = Δt·v_P·v_S/(v_P − v_S), 168 km recomputed.
- L3-04: the epicentre from the distance circles, 42 km.
- Tsunami tasks: √(gh) with constant period, wavelength 200 km → 10 km when the depth goes from 4000 m to 10 m; L3-05 57 min.
- L2-10: the seismology page the task links to confirms the magnitudes 0–4, over 40 permanent stations and the location uncertainty; the example earthquake (no. 149) was not checked.
- L1-06 places the stations opposite the earthquake, where the P-waves do arrive.
