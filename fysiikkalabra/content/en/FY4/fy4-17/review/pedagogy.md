VERDICT: PASS
CONTENT-HASH: cfd78ab88555884b

## Blocking

## Polish
- assets/sims/fy4/fy4-17/sim.js:221 — steel, mercury, 2.0 dm³, rod, depth 5 cm: the rod force (47.7 N) is drawn as a stub hidden in its own break mark, far shorter relative to G than it is (difference of two squeezed arrows) — give the third arrow a minimum length that keeps head and break mark apart.
- content/en/FY4/fy4-17/inquiry.json:594 — check-2 repeats the worked example's density and fraction (640 kg/m³, 64.0 %) — use e.g. a mass of 0.360 kg and update answer, mistakes and solution.
- content/en/FY4/fy4-17/inquiry.json:113 — "pushed deeper and deeper until it is completely under water" followed by "pushed still deeper" is muddled — "An aluminium cube on a rod is lowered into water until it is completely under water."

## Checked
- git diff since the last PASS: lesson and inquiry texts unchanged; only sim.js (phone force diagram: panel 520, arrow length 195).
- Own English run at 390 px: the diagram is longer, arrows and labels stay inside the panel and do not collide, no page errors.
- Aluminium held in water: weight, buoyant force and rod force are clearly ordered and easy to compare.
- Wood held deep (fi run): the downward rod force and the longer buoyant arrow read correctly.
- Steel in mercury: break marks show; the small rod-force stub remains (Polish above).
- Tank picture and wide layout code unchanged; the 360-1280 px layout checks in the packet pass.
- No prediction, check answer or experiment changed; no new disclosure.
- Force-diagram plan unchanged.
- Exercise set not judged (separate review).
