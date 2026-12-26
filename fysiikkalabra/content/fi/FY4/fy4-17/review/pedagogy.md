VERDICT: PASS
CONTENT-HASH: c0a96dcc358ff4c1

## Blocking

## Polish
- assets/sims/fy4/fy4-17/sim.js:215 — steel, mercury, 2.0 dm³, rod, depth 5 cm: the rod force (47.7 N) is drawn as a stub hidden in its own break mark, far shorter relative to G than it is (difference of two squeezed arrows) — give the third arrow a minimum length that keeps head and break mark apart.
- content/fi/FY4/fy4-17/lesson.md:295 — the example substitutes into V_syrj/L³ although m/(ρL³) was derived, and h is not reduced — derive h = m/(ρL²) and substitute into the final symbolic forms.
- content/fi/FY4/fy4-17/lesson.md:103 — "kokonaan veden alla oleva levossa oleva kappale" is heavy — "kokonaan veden alla levossa oleva kappale".
- content/fi/FY4/fy4-17/inquiry.json:594 — check-2 repeats the example's density and fraction (640 kg/m³, 64,0 %) — use a mass of 0,360 kg (72,0 %) and update answer, mistakes and solution.
- content/fi/FY4/fy4-17/lesson.md:234 — the balloon under the ceiling (three forces) has no picture — add a small force diagram.

## Checked
- Diff since the last PASS (commit c952365680): liquid-resistance arrow moved sideways when sinking (sim.js); one simulation lead sentence.
- Own Finnish runs: sinking steel at 390 px and aluminium at 1280 px; no page errors.
- While sinking, the resistance arrow and its label stand clear of the G arrow and its label; it still starts at the cube's lower face and points against the velocity.
- On a phone the arrow stays under the body rectangle, level with the pohja support-force offset.
- Lead sentence "Näkyvillä ovat astia ja kuution voimakuvio." no longer assumes side-by-side panels and discloses no result.
- Predictions, experiments, checks and force-diagram plan unchanged.
- Exercise set not judged (separate review).
