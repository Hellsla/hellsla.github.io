VERDICT: PASS
CONTENT-HASH: fc61b56003950fdb

## Blocking
- none

## Polish
- content/en/FY6/fy6-8/figures.json (opt-flat, opt-line-down, opt-rise, opt-cliff alt texts) — the four option graphs show what each prediction claims, but their alt texts call the points "measured points". A screen-reader user may take the wrong options' shapes as data — say "the points" or "the predicted points" (same in the Finnish source in lessons/FY6/fy6-8/figures.py `_opt_graph`, "Mitatut pisteet").
- lessons/FY6/fy6-8/figures.py OPT_SHAPES "line-down" — the correct option's graph falls by 0.30 V/A (it ends at 0.90 V at 2.0 A). The feedback and the model give 0.20 V/A. This is not an error, because the graph shows the shape of the prediction, not the model's readings. A slope of 0.20 V/A (E = 1.6 V) would match the model readings the feedback quotes.

## Checked
- Diff only: `layout: figures` and one figure for each option of Prediction 1. The options' texts, the correct flag and the feedback are unchanged.
- Recomputed the plotted points (I = 0.25…2.0 A): flat 1.50 V; line-down 1.425→0.90 V (straight, R_s = 0.30 Ω, E = 1.50 V, a plausible new AA); rise 1.05→1.40 V; cliff 1.475→0.34 V, steepening. The screenshots fig-2 and fig-5 match.
- Each figure shows the claim of its own option and nothing more. Only opt-line-down is a straight line that falls, so the figures still give exactly one correct option.
- The feedback numbers still agree with the model: (1.561 − 1.333) : (1.333 − 0.195) = 0.200 V/A, and E = U + R_s I = 1.600 V at both points.
- All axes are the same (0–2.5 A, 0–1.8 V), so a reader cannot be misled by a difference in scale. The "to scale" claim holds for the plotted functions.
- Content hash fc61b56003950fdb at the start and at the end.
