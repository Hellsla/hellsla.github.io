VERDICT: PASS
CONTENT-HASH: 6f778efd954fd383

## Blocking
(none)

## Polish
- inquiry.json:153 — experiment 1's table shows the difference at n = 40 as 0.000500 s and at n = 5 as 0.0760 s, finer than the 0.01 s readings justify — add `"decimals": 3` to the `vir` measure, as in the simulation's readout.
- assets/sims/fy1/fy1-3/sim.js:175 — the long axis ticks stand at 1.4, 1.8, 2.2 … s but the numbers at 1.6, 2.0, 2.4 … s (positions are right) — start the long ticks at 1.6 s.
- lesson.md:168, 182 — the figure and its aria-label say "the difference is larger than"; the text says "the difference looks larger than" — use the text's wording.
- inquiry.json:177, 489, 561 — "cancel each other" — write "partly cancel each other", as the theory does.

## Checked
- All answers recomputed from the task data: example 3.18 ± 0.12 s and 3.8 %, coin 5.24 g, check 2.08 %, ice water 1.5 °C, exit ticket 19.9 g and 2 %, all mistake values.
- Gross-error feedback: mean shifts 0.19 s, half-range 0.09 s to 0.62 s (6.9 times).
- Experiments run in the built page: exp-1 n = 1, 5, 40 gives differences −0.220, +0.076, −0.0005 s and half-ranges 0, 0.25, 0.26 s; exp-2 mean 2.70 s; exp-3 0.525/0.085 = 6.2. Feedback and model answers agree.
- Integer repeat counts (`vary_decimals` 0): the table shows 1, 5, 10, 40.
- Simulation fix: with the mean on T both the green dashes and the black line show; model, readings and fixed series agree with the text and its stated limits.
- The changed sentences (simulated measurements; the simulation's 40 measurements) are correct and keep model values apart from real measurements.
- Definitions, outlier rule, half-range and its limits, single-reading uncertainty, interval comparison and correction condition follow the guardrails.
- Scaled figures: dots, means (2.41 s, 2.59 s) and bars are at the stated values.
- Each choice has exactly one correct option; each experiment isolates its varied parameter.
- Read against the Finnish in full: same claims, conditions, options, correct answers and hints; every number in lesson.md and inquiry.json matches; figure geometry identical.
