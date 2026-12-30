# Science review (delta): Transatlantic lesson 9, temperatures lowered by 10 °C

VERDICT: PASS

Scope: the uncommitted diff of `lesson-09.json`, `l09-graph-parts.svg` and `kalvot/tsc-lesson-9/kalvot_figures.py` only.

## Blocking
None.

## Polish
- `tsc-lesson-9-kaikki.jpg` in this folder still shows the old graph (60.0 to 44.5 °C, axis 40–65). `tsc-lesson-9-T.jpg` was made at the same time, before the change (not opened). Regenerate both before the teacher looks at them.

## Checked (recomputed)
- Exercise 3: readings 51.5 and 41.8 °C; both drops 9.7 K, equal to the foil mean of Table 1. The true start temperature is 50.0 °C, so it stays within the lesson 6 cap ("never above 50 °C").
- Exercise 6: (50.0 − 46.0)/2 = 2.0 K/min; (37.0 − 34.5)/2 = 1.25, given as 1.3 K/min; middle of 43.0 and 40.0 is 41.5 °C, and the drawn curve gives 41.4 °C at 5 min, inside the accepted 41–42 °C. All differences and rates are unchanged.
- Page figure: dot heights match the new tick labels exactly (50, 46, 43, 40, 37, 34.5). The curve is within 0.3 °C of every dot. The alt text and the axis in solution 6(a), 30–55 °C, agree.
- Slide figure (from the code, not rendered): data, scale origin, ticks and alt text all moved by 10; the plotted positions are the same as before.
- Plausibility: Newton cooling to a 20 °C room fits all six readings within 0.35 °C (k about 0.07 per min), so 34.5 °C after 10 min is plausible for a small open cup. "Warm water" and "falls faster at the start" still hold.
- Leftovers: no old temperature in the lesson text, the English or Finnish slide texts, or the figure code.
