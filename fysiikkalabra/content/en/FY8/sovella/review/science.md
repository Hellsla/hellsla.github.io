VERDICT: FAIL
CONTENT-HASH: 81080bb983a00078

## Blocking
- tasks.json:425, 433 and 439 (s3 c) — B: the new task text asks only to "name one other source of uncertainty", but tick 2 also requires "wrote how it affects the count rate", and tick 3 requires the reason "a longer time reduces the relative variation". A complete answer to the question loses points, which is what the change was meant to remove. — Fix in the task text: "Name one other source of uncertainty besides random variation and explain how it affects the count rate. How could the measurement of the far points and of the near points be improved? Justify your answer."

## Polish
- solutions.md:362 and 398 (s3 c) — Find still lists "the more uncertain point", and a common mistake concerns naming it, although the task no longer asks for it. Drop it from Find.
- s3: the background is R_b here but R_bg in the example exam. One symbol for both would be clearer.
- s3 b tick 4 detail (carried) — describes only the fitted line; the tick also accepts the ratio of two distant points.

## Checked
- Delta review: judged only the changes since the version I passed: the intro, s2 c, s3 c, s4 b, the subscripts and the s5 a reasonableness step.
- Subscripts: λ_g, λ_r, E_g, E_r and R_b replace the Finnish ones everywhere in tasks and solutions; no old subscript is left, and no value moved to the wrong colour (557.7 nm → 2.22 eV, 630.0 nm → 1.97 eV, background 22.4 1/min).
- s2 c: 0.5^(20/5.27) = 0.072, so "about 7 %" is right. The quoted tick exists in part c.
- s3 c recomputed: 72 ± 10 1/min (14 %), 3026 ± 55 1/min (1.8 %), 1 mm at 3.3 cm gives about 6 %. The solution itself gives the effect and the reasons that the ticks ask for.
- s4 b: 1.755/0.245 = 7.163; 7.2 and 7.16 are both inside the tolerance.
- s5 a: 2.0/4.47 = 0.447 of a half-life, "less than half", and 2^0.447 = 1.36, "about a third more". Right; the proportion is 3.67 %.
- s5 c: 3.49 a, 43 000. The intro now asks for its reasonableness tick.
- The texts agree with the Finnish set; practice.py check: OK, 84 points.
