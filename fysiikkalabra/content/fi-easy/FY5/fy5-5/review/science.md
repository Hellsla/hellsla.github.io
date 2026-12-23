VERDICT: PASS
CONTENT-HASH: bc830b2810cc392f

## Blocking
None.

## Polish
- assets/sims/fy5/fy5-5/sim.js:173 — at koe 1's start (10 t, 2 t, 4,0 m) the force arrows are 8,75 canvas px long: a head with no shaft. They now point clearly towards the other boulder, but on a phone they look like small triangles, not arrows — a shorter head for short arrows would leave a visible shaft.
- assets/sims/fy5/fy5-5/sim.js:78 — "Aseta alkutila" of koe 2 leaves an unvisited point (4 m, 417 µN) in the graph, because the masses are set before r — clear the points after the initial state is set.
- content/fi-easy/FY5/fy5-5/lesson.md:139 — the Sun's mass and radius come from the Sun Fact Sheet (lesson-answers.py), not the planet table — name both sources.
- content/fi-easy/FY5/fy5-5/inquiry.json:350 — the only datum, 6378 km, has four figures, so it supports 2642 km; no reason is given for 2640 km — put 2642 km first or give the reason.
- content/fi-easy/FY5/fy5-5/lesson.md:117 — weight is defined as the Earth's pull, but the table and check 1 use weight on the Moon — add "tai muun taivaankappaleen".

## Checked
- The previous Blocking item is fixed: the longest arrow is 175 px and the head at most 1,3 times as wide as long; directions read correctly at 1280 and 390 px.
- Sim run at both widths, 8 settings each (1–10 t, 2,0–10 m): F₁, F₂, a₁, a₂ and F·r² match my own model; no page errors.
- Fixed scales: arrow length is proportional to F and a, except the stated shortest arrow; the scale bars are right; arrows stay on the canvas.
- All numbers of the text, table, example, predictions, experiments, Moon test, transfer, checks and exit ticket recomputed: they agree.
- The law, its conditions (point masses, spherical symmetry), centre distance, units and γ are right.
- Newton III and the accelerations agree in text, feedback, model answers and summary.
- Experiments isolate m₂ and r; the start states give the quoted readings.
- One right option in each choice; distractors, feedback and mistake values are right.
- Text figures: graph points, planet arrows, field arrows and force pairs are right.
- Scope: orbital speed is left to the next chapter; field strength is marked as deepening.
