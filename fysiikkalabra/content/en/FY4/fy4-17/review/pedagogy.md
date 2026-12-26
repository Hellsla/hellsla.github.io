VERDICT: PASS
CONTENT-HASH: ea9f50743b21bfcb

## Blocking

## Polish
- assets/sims/fy4/fy4-17/sim.js:215 — steel, mercury, 2.0 dm³, rod, depth 5 cm: the rod force (47.7 N) is drawn as a stub hidden in its own break mark, far shorter relative to G than it is (difference of two squeezed arrows) — give the third arrow a minimum length that keeps head and break mark apart.
- content/en/FY4/fy4-17/inquiry.json:594 — check-2 repeats the worked example's density and fraction (640 kg/m³, 64.0 %) — use e.g. a mass of 0.360 kg and update answer, mistakes and solution.
- content/en/FY4/fy4-17/inquiry.json:113 — "pushed deeper and deeper until it is completely under water" followed by "pushed still deeper" is muddled — "An aluminium cube on a rod is lowered into water until it is completely under water."

## Checked
- Diff since the last PASS (commit c952365680): liquid-resistance arrow moved sideways when sinking (sim.js); one simulation lead sentence.
- Own English run: ice rising at 390 px; sinking checked in the Finnish runs (same drawing code); no page errors.
- While sinking, the resistance arrow and its label stand clear of the G arrow and its label; it still starts at the cube's lower face and points against the velocity.
- On a phone the arrow stays under the body rectangle, level with the pohja support-force offset.
- Lead sentence "You see the vessel and the free-body diagram of the cube." no longer assumes side-by-side panels and discloses no result.
- Predictions, experiments, checks and force-diagram plan unchanged.
- Exercise set not judged (separate review).
