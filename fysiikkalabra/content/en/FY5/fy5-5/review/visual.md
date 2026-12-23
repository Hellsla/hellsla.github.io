VERDICT: FAIL
CONTENT-HASH: 2144b9e7160fb983

## Blocking
- [Major] `assets/sims/fy5/fy5-5/sim.js` (`arrow`, `D1`/`D2`): force arrows at the new 3 px minimum (about $45\,\mu\text{N}$ and below on a laptop, $73\,\mu\text{N}$ and below on a phone, e.g. $(m_1, m_2, r)$ = (10 t, 1 t, 10 m), (1 t, 1 t, 2 m), and on a phone nearly the same at (10 t, 10 t, 9 m)) do not read as arrows. The head is about 2 px long and 9 px wide, and its mitred dark rim adds a spike, so it looks like a vertical needle pointing up or down. The direction, towards the other boulder, is lost, although "How to use" calls this the shortest arrow. Fix: join the rim with `p.ROUND` and keep the head no wider than about 1.4 times its length, so the tip clearly points sideways. If that needs a minimum longer than 3 px, take that to the teacher (the commit gives B 911 for the value). Check at 390 px.

## Polish
- [Minor] simulation at 1280 px: the full-screen button still covers part of "N" in the "500 µN" scale label, now the fixed force scale. Move `yS1`/`yS2` about 14 px down in the `WIDE` layout.
- [Minor] simulation, default state (10 t, 2 t, 4 m): with the fixed scale both force arrows are small heads inside the rocks and are easy to miss on a phone. Consider this when fixing the head shape.

## Checked
- sim-390, sim-1280, lab-1280, exp-koe-1-390-1, exp-koe-2-390-1, stage-tutki-390-1, example-390-2.
- Own canvas captures at 390 and 1280 px: (10,10,2), (10,10,6), (10,10,9), (10,6,4), (10,1,10), (1,1,2), with enlarged crops of the minimum arrows.
- Delta: the new Reasonableness sentence and its aligned chain render well. The "How to use" change (source text in the diff) is clear English. The fixed scales cause no label collisions.

## Scores
illustrations 3 · typography 5 · Finnish 5 · accessibility 3
