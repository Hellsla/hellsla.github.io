VERDICT: PASS
CONTENT-HASH: 74c64be883195e14

## Blocking

## Polish
- content/fi-easy/FY4/fy4-17/lesson.md:58 — "Sitä sanotaan nimellä noste" is unidiomatic — "Sitä sanotaan nosteeksi".
- content/fi-easy/FY4/fy4-17/inquiry.json:68 — "Mänty haluaa nousta" supports the misconception that wood wants to rise — "Mäntykuutio nousisi, koska sen paino on pienempi kuin noste."
- content/fi-easy/FY4/fy4-17/lesson.md:97 — the subheading "Arkhimedeen laki" repeats the formula section's heading — "Kuinka suuri noste on?"
- content/fi-easy/FY4/fy4-17/inquiry.json:594 — check-2 repeats the example's density and fraction (640 kg/m³, 64,0 %) — use a mass of 0,360 kg and update answer, mistakes and solution.
- assets/sims/fy4/fy4-17/sim.js:221 — steel, mercury, 2.0 dm³, rod, depth 5 cm: the rod force is a stub hidden in its own break mark — give the arrow a minimum length that keeps head and break mark apart.

## Checked
- git diff since the last PASS: lesson and inquiry texts unchanged; only sim.js (phone force diagram: panel 520, arrow length 195).
- Own clear Finnish run at 390 px: the diagram is longer, arrows and labels stay inside the panel and do not collide, no page errors.
- Aluminium held in water: weight, buoyant force and rod force are clearly ordered and easy to compare.
- Wood held deep (fi run): the downward rod force and the longer buoyant arrow read correctly.
- Steel in mercury: break marks show; the small rod-force stub remains (Polish above).
- Tank picture and wide layout code unchanged; the 360-1280 px layout checks in the packet pass.
- No prediction, check answer or experiment changed; no new disclosure.
- Force-diagram plan unchanged.
- Exercise set not judged (separate review).
