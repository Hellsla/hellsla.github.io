VERDICT: PASS
CONTENT-HASH: 59da7d6b212e8992

## Blocking

## Polish
- assets/sims/fy4/fy4-17/sim.js:221 — steel, mercury, 2.0 dm³, rod, depth 5 cm: the rod force (47.7 N) is drawn as a stub hidden in its own break mark, far shorter relative to G than it is (difference of two squeezed arrows) — give the third arrow a minimum length that keeps head and break mark apart.
- content/fi/FY4/fy4-17/lesson.md:295 — the example substitutes into V_syrj/L³ although m/(ρL³) was derived, and h is not reduced — derive h = m/(ρL²) and substitute into the final symbolic forms.
- content/fi/FY4/fy4-17/lesson.md:103 — "kokonaan veden alla oleva levossa oleva kappale" is heavy — "kokonaan veden alla levossa oleva kappale".
- content/fi/FY4/fy4-17/inquiry.json:594 — check-2 repeats the example's density and fraction (640 kg/m³, 64,0 %) — use a mass of 0,360 kg (72,0 %) and update answer, mistakes and solution.
- content/fi/FY4/fy4-17/lesson.md:234 — the balloon under the ceiling (three forces) has no picture — add a small force diagram.

## Checked
- git diff since the last PASS: lesson and inquiry texts unchanged; only sim.js (phone force diagram: panel 520, arrow length 195).
- Own Finnish run at 390 px: the diagram is longer, arrows and labels stay inside the panel and do not collide, no page errors.
- Aluminium held in water: weight, buoyant force and rod force are clearly ordered and easy to compare.
- Wood held deep (fi run): the downward rod force and the longer buoyant arrow read correctly.
- Steel in mercury: break marks show; the small rod-force stub remains (Polish above).
- Tank picture and wide layout code unchanged; the 360-1280 px layout checks in the packet pass.
- No prediction, check answer or experiment changed; no new disclosure.
- Force-diagram plan unchanged.
- Exercise set not judged (separate review).
