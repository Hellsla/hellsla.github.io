VERDICT: PASS
CONTENT-HASH: f8c9b83c5cb74417

## Blocking

## Polish
- assets/sims/fy4/fy4-3/sim.js:872 — on the frictionless surface with v0 = 1,0 m/s the run lasts 13 s (1 s push + 12 s), but the (t, v) graph stops at 6 s and the dot disappears while the box keeps moving. This was already so before the change and it misleads no one, but a student can wonder where the curve went — let `tmax` follow the run, or say so in `howto`.
- assets/sims/fy4/fy4-3/sim.js:1095 — at 390 px the present-moment halo at t = 0 covers the "0" label on the graph axis (fy4-3-sim-390.png). This is a drawing detail only.
- lesson.md:361 — "Moottorin voima 48 kN on tarkka arvo … eikä sitä tarvitse pyöristää": 96 kN has two significant figures, just like 48 kN, so the sentence about an exact value is not needed and sits uneasily with the guardrail on significant figures. A wording matter only.

## Checked
- I read the whole packet: course and slot, glossary, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails and docs/force-diagrams.md. I checked `git diff origin/main...HEAD -- sim.js`: only drawing code changed (crate, hand, backdrop, floor, cards, curve glow, arrow drawn by canvas path). `advance`, `solveEnd`, `finish`, `params`, the forces F/Fmu/sumFx, simState, controls, readout and texts are unchanged.
- The arrow rewrite keeps the length scale × force (the tip sits at L, at least 12 px). The direction comes from atan2 under translate/rotate. In Playwright at 3,0 m/s on the wooden floor, F = 110 N is drawn longer than G = 98,1 N; F ends at the rear side, F_μ starts at the rear bottom corner, and v is blue in the situation picture, not on the diagram.
- I ran the sim headless at v0 = 3,0 m/s: s/tl/vl = 1,125/0,75/0 (mat), 2,25/1,5/0 (wooden floor), 4,5/3,0/0 (ice), 12/4,0/3,0 (frictionless). These match the model answer, the hints and pred-1's feedback.
- I recomputed: push a = 9,0 m/s², F = 130/110/100/90 N, G = 98,1 N, F_μ·s = 45 N·m, exp-1 answer 9,0 m with mistakes 2,25/4,5/5,625 (the linear interpolation is right), siirto 680 N (mistake 160 N), the example's 96 kN.
- exp-1 locks v0 and varies only the surface, and simState gives s, tl, vl.
- Predictions, interpret, virhe and check-1…3: exactly one right option in each, and every distractor's feedback is right. Conveyor: no friction at constant velocity. Normal force's pair: the book on the table. The 0,07 s reading of about 1,4 N agrees with the figure (fy4-3-fig-6-390.png).
- Force figures (curling, skaters, systems, car, plane, lamp model, crate options): no third-law pair on one diagram, lengths match the motion, friction drawn from the outline.
- Theory: the first law (Σ F = 0 ⇔ constant v, rest included), the third law (same kind, different bodies), the choice of system, and three misconceptions. All are consistent with the summary, the exit ticket and the sim's boxes.
- Hash at start and end: f8c9b83c5cb74417.
