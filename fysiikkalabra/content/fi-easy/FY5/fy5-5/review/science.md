VERDICT: PASS
CONTENT-HASH: 7a0c6617a5b14e3a

## Blocking

## Polish
- assets/sims/fy5/fy5-5/sim.js:64 — in koe 1 the red arrows keep one length (27,5 px) while the force grows from 83,4 to 417 µN, because the scale follows the masses; only the bar's number changes. The howto says so, but the koe 1 intro does not — add there: compare the readings, not arrow lengths, between masses.
- assets/sims/fy5/fy5-5/sim.js:130 — at koe 1's start (10 t, 2 t, 4,0 m) a₁ is drawn at the minimum length (12,8 px at 390 px, true 6,5 px), so the arrows show about 1:2,5 instead of 1:5. The howto states the minimum — a smaller minimum for accelerations would keep the ratio.
- content/fi-easy/FY5/fy5-5/lesson.md:139 — masses and radii are credited to the Planetary Fact Sheet only, but the Sun's come from the Sun Fact Sheet (lesson-answers.py) — name both.
- content/fi-easy/FY5/fy5-5/inquiry.json:350 — the only datum, 6378 km, has four figures, so 2642 km is the answer it supports; 2640 km has no stated reason — give the reason or put 2642 km first (the tolerance accepts both).
- content/fi-easy/FY5/fy5-5/lesson.md:117 — weight is defined as the Earth's pull, while the table and check 1 use weight on the Moon — add "tai muun taivaankappaleen".

## Checked
- Every number in the text, table, example, predictions, experiments, Moon test, transfer, checks and exit ticket recomputed with own formulas: all agree.
- Law, its conditions (point masses, spherical symmetry, centre distance), units and γ right.
- Newton III and accelerations consistent in text, figures, feedback, model answers and summary.
- Sim run in the preview at 1280 and 390 px, 192 settings: F₁, F₂, a₁, a₂ match F = γm₁m₂/r² and a = F/m; no page errors.
- New arrow scale: fixed with distance, 110 px at 2 m, 48,9 at 3 m, 12,2 at 6 m, as 1/r² requires; the changed assertions (bars 5 and 500 µN) are the right values, and the two added ones test the inverse square.
- Force arrows start at the body they act on, point to the other body and are equal; accelerations drawn apart in orange.
- Experiments isolate m₂ and r; the captured initial states give the quoted readings.
- Each choice item has exactly one right option; distractor feedback and the numeric mistake values are right.
- Figures: graph points lie on the curve; g arrows proportional; field arrows point to the centre.
