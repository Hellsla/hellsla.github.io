VERDICT: PASS
CONTENT-HASH: e8b80c8fe87009f8

## Blocking
(none)

## Polish
- inquiry.json:421 (siirto, solution) — the 7000 N net force is drawn wholly as tyre friction; at 72 km/h there is also some air resistance. The answer (the net force) is unaffected — add "ilmanvastus jätetään huomiotta" to the solution's Voimakuvio step.
- lesson.md:222 (Tulos) — the two-figure rounding is justified by 5,20 kN alone; the difference depends equally on the mass 480 kg (read as three figures, ±1 kg is ±10 N in mg) — name both data.
- inquiry.json:3 (contribution) — "löydetään kärryn mittauksista", but the numbers are the model's values, as the rest of the lesson says — "simulaation mallin arvoista".
- assets/sims/fy4/fy4-4/sim.js:163, `motion()` — the velocity arrow has a minimum length of 10 px, so below 0,56 m/s it no longer shortens with the speed; in Koe 3 the student watches just that arrow near the turning point — lower the minimum, as was done for the acceleration arrow (4 px).

## Checked
- Recomputed with own formulas: worked example (4708,8 N; 1,02 m/s²; wrong route 10,8), siirto 7000 N, check-2 1,0, check-3 1,67 m/s² and N 11,8 N, every listed mistake value: all agree.
- Simulation run in the preview at six settings: a = 1, 2, 2, 0,667, 2, −2 m/s²; own numerical integration gives the same end times, positions and velocities.
- Koe 1–3: starting state, locked parameters and measured keys isolate the varied one; Koe 3 to the left ends at −0,50 m/s, so the reversal is seen.
- Predictions, Koe 3 question, kertaus, check-1: one correct option each; feedback physics and numbers right.
- Option figures: T > G, T = G, T < G and an invented F; each wrong one has a single error, and its feedback names it.
- Force diagrams (kokonaisvoima, nosturi, esimerkki, malli-kirja): forces, directions, proportions and accelerations agree with the motion; no third-law pairs; v and a off the body.
- Graph points and slopes match a = ΣF/m for 0,50 kg and 1,0 kg.
- Truck explanation: equal driving force stated as a condition, rolling resistance mentioned, mass and weight kept apart.
- Exit ticket, summary, formula section and newton's definition are consistent and in FY4 scope.
