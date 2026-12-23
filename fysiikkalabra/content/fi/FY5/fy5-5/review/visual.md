VERDICT: FAIL
CONTENT-HASH: 0d0ca456f5abc83b

## Blocking
- [Major] assets/sims/fy5/fy5-5/sim.js (sim-390, exp-koe-1, own 360 px render) — in experiment 1's start state (10 t, 2 t, 4 m) the force arrows are not readable: 5,5 canvas units, about 2,7 px at 360 px (about 5 px at 1280), drawn as a head about 2 px long and 7 px wide with no shaft. It reads as a sliver on the rock, and direction is hard to see. Growth is visible: about 8 px at 6 t and 13,5 px at 10 t, where they are clearly arrows. — This is the first state of prediction 1, and students are told to compare the force arrows and see attraction. — Keep true-to-scale lengths and choose a start state where forces show, e.g. r = 2,0 m for the default, ennuste-1 and koe-1 (22 units at 2 t, 110 at 10 t; update the quoted 83,4 µN, 8,34 and 41,7 nm/s² and the tests). If r = 4 m and the fixed scale are a teacher decision (commit cites B 911), record that the teacher accepts this start view.

## Polish
- [Minor] sim-1280, lab-1280 — the fullscreen button still covers part of "N" in "500 µN" — move the scale bars down or left.
- [Minor] inquiry.json howto — "piirretään lyhimpänä nuolena" is unclear — "Hyvin pieni voima tai kiihtyvyys piirretään lyhyenä nuolena, jotta sen suunta näkyy. Sen pituus ei silloin ole mittakaavassa."
- [Minor] sim at 1 t, 1 t, 10 m (360 px) — floored arrows are dots or slivers without readable direction — a slightly longer floor with a narrower head.

## Checked
- contact-1, contact-4, sim-390, sim-1280, lab-1280, exp-koe-1-390-1, exp-koe-2-390-1, example-390-2, fig-7-390
- own renders of preview/fy5-5.html at 360 px: 10/2 t 4 m, 10/6 t 4 m, 10/10 t 4 m and 2 m, 10/1 t 2 m, 1/1 t 10 m; at 1280 px: 10/10 t 4 m
- previous blocker (disproportionate minimum length) is fixed: accelerations read 1 : 5 at the start state
- Järkevyys wording and chain fine at 390 px; solution wording judged from the diff

## Scores
illustrations 3 · typography 5 · Finnish 4 · accessibility 3
