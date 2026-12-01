VERDICT: PASS
CONTENT-HASH: 0bd5a3e23723e764

## Blocking

## Polish
- content/fi/FY1/fy1-3/exercises/exercises.json L3-01 — the tolerance 0.17 is wide. It is there so that the stated "−2 %" is accepted, but it also accepts −1,5 %. This is acceptable as it stands. Fix if you like: keep 0.17, or tighten it and drop the "−2 % kelpaa" sentence.

## Checked
- The previous Blocking item on L2-08 is fixed. The feedback (exercises.json:313) and the model answer (solutions.md:223) now use the full ranges and call them "vaihteluväli". From the table the ranges are 14,5 − 14,1 = 0,4 s and 14,5 − 14,2 = 0,3 s, and 0,3 / 0,06 = 5,0, so "vähintään viisinkertainen" is exact. The means are 14,30 s and 14,36 s.
- The previous Polish items are done. "Tämä ei kuitenkaan todista" fixes the pronoun. The L3-01 rounding sentence now gives a reason.
- L2-08: the new prompt sentence asks the student to compare the difference with the scatter within each series. Exactly one option is still correct. The reworded distractor feedback on 14,300 s is still right.
- I recomputed everything in one script, and my values match answers.py and exercises.json:
  - L3-01: Δt_sys = τ₂ − τ₁ = −0,06 s, t_oikea = 3,44 − (−0,06) = 3,50 s, ε = −1,714 %. The sign is right. The reading as the denominator gives −1,744 %, which is also accepted.
  - L3-03: the unit conversions 80,5 mm = 8,05 cm and 0,0809 m = 8,09 cm are right. The mean is 8,06 cm, so Δx_sys = 0,06 cm. In part b) the half-range is 0,025 cm, so "noin kaksi kertaa" holds.
  - L3-06: t = 730 km / c = 2,435 ms, 60 ns / t = 0,002464 %, and c · 60 ns = 18 m.
- L2-09 was renamed to L3-06 everywhere: exercises.json, solutions.md and answers.py. No reference to L2-09 is left. The level counts are 9/8/6, above the minimums 5/4/3.
- The solutions of L3-01 and L3-03 are complete. Each solves symbolically before substituting (t_oikea = t_lukema − Δt_sys; the half-range formula) and does a real check.
- The hash was 0bd5a3e23723e764 at the start and at the end.
