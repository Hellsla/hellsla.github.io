VERDICT: PASS
CONTENT-HASH: 872579fc1d404784

## Blocking
(none)

## Polish
- assets/sims/fy1/fy1-3/sim.js:24 — `sg()` tests the sign before rounding, so at n = 40, 0,15 s, no systematic error (mean − T = −0,0005 s) the readout shows −0,000 s — drop the sign of a value that rounds to zero.
- inquiry.json:178, 490, 562 — "kumoavat toisensa" says the errors cancel completely; the theory and the exit ticket say "kumoavat osin toisensa" — use the same words.
- inquiry.json:3 and lesson.md:329 — "satunnaisvirhe pienenee keskiarvolla" / "toistot pienentävät satunnaisvirhettä": lesson.md's theory is more exact (the effect on the mean fades, the scatter of single results does not) — write "satunnaisvirheen vaikutus keskiarvoon pienenee".

## Checked
- Hash the same at the start and the end.
- Every number of the worked example, siirto, check-2, the ice-water data, karkea and the exit ticket recomputed from the task data with own formulas: all agree with the text and lesson-answers.py.
- Experiments 1–3 recomputed from the model and read from `simState` on the preview page: means 2,18 / 2,476 / 2,3995 s; with +0,30 s 2,48 / 2,767 / 2,6995 s; half-range 0,085 → 0,525 s, ratio 6,18. Feedback, tolerances and model answers agree.
- Each experiment locks the two other parameters and varies one; the fixed series has mean 0,000 and standard deviation 0,97, as the model box implies.
- Simulation code: readings, mean, half-range and difference follow the stated model; extreme readings stay on the axis; the ball accelerates uniformly down the ramp; values are called model values.
- Figures to scale: error-types (means 2,41 and 2,59 s), compare-intervals and example-plot coordinates converted back to seconds match their labels.
- Definitions (error, uncertainty, resolution, repeatability, trueness, three error kinds) agree with the glossary and guardrails; half-range is called an estimate of scatter and its limits are stated.
- Outlier handling and interval comparison follow the guardrail wording.
- Every choice task has exactly one right option; distractor feedback is physically right.
- Scope: inside FY1's measurement and reliability content.
