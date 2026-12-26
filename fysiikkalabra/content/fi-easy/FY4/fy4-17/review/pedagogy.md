VERDICT: PASS
CONTENT-HASH: 019aa76aff672f98

## Blocking

## Polish
- content/fi-easy/FY4/fy4-17/lesson.md:58 — "Sitä sanotaan nimellä noste" is unidiomatic — "Sitä sanotaan nosteeksi".
- content/fi-easy/FY4/fy4-17/inquiry.json:68 — "Mänty haluaa nousta" supports the misconception that wood wants to rise — "Mäntykuutio nousisi, koska sen paino on pienempi kuin noste."
- content/fi-easy/FY4/fy4-17/lesson.md:97 — the subheading "Arkhimedeen laki" repeats the formula section's heading — "Kuinka suuri noste on?"
- content/fi-easy/FY4/fy4-17/inquiry.json:594 — check-2 repeats the example's density and fraction (640 kg/m³, 64,0 %) — use a mass of 0,360 kg and update answer, mistakes and solution.
- assets/sims/fy4/fy4-17/sim.js:215 — steel, mercury, 2.0 dm³, rod, depth 5 cm: the rod force is a stub hidden in its own break mark — give the arrow a minimum length that keeps head and break mark apart.

## Checked
- Diff since the last PASS (commit c952365680): liquid-resistance arrow moved sideways when sinking (sim.js); one simulation lead sentence.
- No fi-easy capture: sinking checked in the Finnish runs at 390 and 1280 px (same drawing code); no page errors.
- While sinking, the resistance arrow and its label stand clear of the G arrow and its label; it still starts at the cube's lower face and points against the velocity.
- On a phone the arrow stays under the body rectangle, level with the pohja support-force offset.
- Lead sentence "Näet astian ja kuution voimakuvion." no longer assumes side-by-side panels and discloses no result.
- Predictions, experiments, checks and force-diagram plan unchanged.
- Exercise set not judged (separate review).
