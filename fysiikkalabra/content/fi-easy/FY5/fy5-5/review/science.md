VERDICT: FAIL
CONTENT-HASH: 773aed6931810af5

## Blocking
- assets/sims/fy5/fy5-5/sim.js:174 (with :115) — A. At the default state, which is also koe 1's start (10 t, 2 t, 4,0 m), the force arrows do not show the force's direction. The fixed scale makes them 5,5 canvas px long, so the head is 4,4 px long, but `hw = max(0,45h, 0,38H)` keeps it 14,6 px wide on phones (9,1 px at 1280). There is no shaft. At 390 px the sharpest tips point up and down from the centres, so F₁ and F₂ look like vertical forces, though the law gives forces towards the other boulder. The howto and prediction 1's feedback ("voimanuolet ovat yhtä pitkät") send the student to these arrows. — Never draw the head wider than it is long (e.g. `hw = min(max(0.45h, 0.38H), 0.5h)`) and leave a visible shaft; or start prediction 1 and koe 1 at a smaller r (22 px at 2,0 m) and update the quoted numbers in every language and the tests.

## Polish
- assets/sims/fy5/fy5-5/sim.js:78 — "Aseta alkutila" of koe 2 leaves an unvisited point (4 m, 417 µN) in the graph, because the masses are set before r — clear the points after the initial state is set.
- content/fi-easy/FY5/fy5-5/lesson.md:139 — the Sun's mass and radius come from the Sun Fact Sheet (lesson-answers.py), not the planet table — name both sources.
- content/fi-easy/FY5/fy5-5/inquiry.json:350 — the only datum, 6378 km, has four figures, so it supports 2642 km; no reason is given for 2640 km — put 2642 km first or give the reason.
- content/fi-easy/FY5/fy5-5/lesson.md:117 — weight is defined as the Earth's pull, but the table and check 1 use weight on the Moon — add "tai muun taivaankappaleen".

## Checked
- All numbers of the text, table, example, predictions, experiments, Moon test, transfer, checks and exit ticket recomputed: they agree.
- The law, its conditions, centre distance, units and γ are right.
- Newton III and accelerations agree in text, feedback, model answers and summary.
- Sim run at 1280 and 390 px, 12 settings each: F₁, F₂, a₁, a₂ match my model; no page errors.
- Fixed scale: length proportional to F; scale bars right.
- Experiments isolate m₂ and r; the start states give the quoted readings.
- One right option in each choice; distractors, feedback and mistake values are right.
- Text figures: graph points, planet arrows, field arrows and force pairs are right.
