VERDICT: PASS
CONTENT-HASH: 1b5cc501ec905102
SCOPE: delta experiment,numbers from 88ddf48a88710cdc base 722e0b2

## Blocking

## Polish
- [Minor] Example 3 solution, Answer line — the parenthesis "(96.3 W -> 97 W)" rounds the three-figure value, while the substitution shows 96.311 W; write "(96.311 W -> 97 W)" so the rounding reads directly from the line above.
- [Minor] (carried from round 1) fy8-7-fig-6-390 — dense y ticks; fy8-7-fig-3-390 — grey text "fast, no light" is low contrast.

## Checked
- Delta: inquiry.json Example 3 (answer 96.3 -> 97, solution Answer line). Opened fy8-7-stage-sovella-390-1 and -2: the task prompt, kW/nm/W units in LaTeX, answer field with unit W and Check button render cleanly, nothing clipped, layout intact.
- The solution itself sits behind the closed button and is not in a capture; I judged its source text: LaTeX units and display formula are well formed, order principle -> formula -> conversions -> substitution -> answer -> reasonableness kept.
- Not opened: figures, 1280 px captures and exercises (unchanged by the diff).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
