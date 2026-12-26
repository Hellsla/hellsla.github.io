VERDICT: FAIL
CONTENT-HASH: d61aa01846a18e69

## Blocking
- [Major] assets/sims/fy4/fy4-17/sim.js, force diagram (exp-1, exp-2, sim-390, sim-t25/t50/t100-390) — the arrows are still stubs. `len: 150` helps too little, because `S = D.len/(2700·V·g)` is unchanged. At 390 px pine G is about 10–12 px, almost only arrowhead. Birch G and F_noste are about 20 px, F_p in exp-1 about 15 px. — Experiments 1 and 2 ask the student to compare these forces. — Use `S = D.len/(1000·V·g)`. Water and seawater forces still fit `room`, pine G becomes about 33 px, and `fitArrows` already shortens aluminium, steel and mercury with the break mark. Keep G's label clear of the box.
- [Major] sim.js, moving state (sim-t25-390) — the tiny F_v is only a dot on the box edge, and its label sits against G's label, reading as one expression "G F_v" (in sim-t50-390 the label floats over an almost invisible dot). — Broken, ambiguous notation in the force diagram. — Draw F_v and its label only when the drawn arrow is long enough to show a shaft and head (the readout keeps the value), and give its label a place clear of G's.

## Polish
- [Minor] inquiry.json sim `text` — "Oikealla näkyy kuution voimakuvio" is wrong on a phone, where the diagram is below — "Näet astian ja kuution voimakuvion."
- [Minor] inquiry.json experiments — "Kirjaa mittaus" versus "simulaation lukemat" — write "Kirjaa lukemat".
- [Minor] figure ydin, left panel (theory-1280-1, fig-3-390) — the F_noste label almost touches the G arrow — move the label a few units left.

## Checked
- sim-390, sim-t25-390, sim-t50-390, sim-t100-390, sim-1280, sim-t25-1280, sim-t100-1280.
- exp-1/2/3/4-390-1, lab-1280, a 3x crop of the exp-1, exp-2 and t25 diagrams.
- fig-3-390, theory-1280-1/2, example-390-1, open-tarkista-1280-3, contact-1.
- Changed check-figure and malli-lanka descriptions judged from the diff only.
- Mercury and settled-bottom states are not captured; not judged.

## Scores
illustrations 3 · typography 3 · Finnish 4 · accessibility 3
