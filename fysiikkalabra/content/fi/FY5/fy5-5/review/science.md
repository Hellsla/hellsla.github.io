VERDICT: PASS
CONTENT-HASH: 868be97319692030

## Blocking

(none)

## Polish
- meta.json:7 (goals) — still names field strength as a plain goal ("painovoima ja gravitaatiokentän voimakkuus"), while the lesson, curriculum.json and the MAOL guide (field strength is not a central content) treat it as syventävä — fix: copy the curriculum's wording.
- inquiry.json `siirto`, mistake 6378 — the task and the solution compare forces, the feedback argues with g ∝ 1/r² from the advanced section — fix: write F ∝ 1/r².
- inquiry.json `koe-2` / sim.js `record()` — Aseta alkutila leaves a second point at r = 4 m in the graph (seen in the capture), because the masses are set before the distance. The point is a true value of the model, but the student has not measured it — fix: clear the points after the initial state is set.

## Checked
- Read: the whole packet (lines 1–1278: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails) and the MAOL lines on gravitation.
- Table recomputed from M and R: 1,62; 3,71; 9,80; 24,8; 274 m/s²; the note on rounded masses is needed and there.
- Text numbers: 0,28 µN, 1,96 N, 3,3·10⁻²⁵ m/s², 8,9 m/s² at 300 km, wrong solution 4427 → 4400 m/s².
- Worked example 1,986·10²⁰ N, Moon's acceleration 2,70·10⁻³ m/s².
- Experiments: 83,4 µN with 8,34 and 41,7 nm/s²; 250 µN at 6 t; 742, 185, 82,4 and 66,7 µN; F r² = 6674 µN·m²; ratio 4,01.
- Moon test 2,724 against 2,698 mm/s² (1,0 % apart); height 2642 km; check 2: 9,0 N; all mistake values follow from the mistake named.
- F(r) graph: the drawn points are at the computed heights; third-law arrows are equal in every figure.
- Simulation: F1 = F2, a = F/m, spheres to scale (radius 0,93 m at 10 t, no overlap at 2,0 m), 0,3 mm in a minute correct; limits stated.
- Point-mass and spherical-symmetry condition, rotation and flattening of the Earth, and Cavendish's density measurement are stated correctly.
- Every choice has exactly one right option, and the distractors' feedback is right.
