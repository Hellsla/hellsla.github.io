VERDICT: PASS
CONTENT-HASH: 4bc50d9bbec5e718

## Blocking

## Polish

## Checked
- I read the whole packet: course goals, scope, slot, glossary, check results, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, the full sim.js, the screenshot list, the guardrails and docs/force-diagrams.md. The hash was the same at the start and at the end.
- The diff of `git diff origin/main...HEAD -- assets/sims/fy4/fy4-3/sim.js` changes only drawing code: the crate, its shadow, the hand, the backdrops and floors, the cards, the graph's glow and halo, and the arrow renderer. `advance`, `solveEnd`, `finish`, F and Fμ, `simState`, the adapter and the controls are unchanged.
- The new `arrow()` still puts the tip at L = |F|·S (at least 12 px) from the point of application. Forces stay red with a filled head, velocity stays a thin blue open-headed arrow above the box, and the force diagram is still a rectangle. Every force is drawn to the same scale.
- I ran the sim in Chromium using a local harness, puulattia at v0 = 3,0 m/s. During the push the diagram shows F ending at the rear side, Fμ from the rear bottom corner, G and N of equal length, and nothing pointing forward. After release only G, N and Fμ remain. Results: s = 2,25 m, t = 1,50 s, v = 0. Kitkaton: s = 12 m, t = 4,0 s, v = 3,0 m/s. No page errors.
- One script recomputed every number in lesson-answers.py with my own formulas: 96 kN, 98,1 N, push 9,0 m/s² and 130/110/100/90 N, sliding distances 1,125/2,25/4,5 m and times 0,75/1,5/3,0 s, 680 N and 160 N. All agree. The exp-1 numeric answer is 9,0 m, from Fμ·s = ½mv0² = 45 J (this also checks the mistake values 2,25 and 4,5).
- inquiry.json: exactly one correct option in pred-1, pred-2, kertaus, tormays, virhe, check-1 and check-2. Each distractor's feedback is right physics. exp-1 locks v0 and varies only the surface, and simState gives the measured keys s, tl and vl.
- Sensor figure: the readings mirror each other, the peak is about 4 N at 0,10 s, contact lasts 0,05–0,15 s, and about 1,4 N at 0,07 s. This agrees with the feedback.
- Force figures: curling, luistelijat, systeemit, auto and kone, plus check-3's model answer. Third-law pairs are on different bodies, internal forces are left out of the system diagram, and lengths match the stated equilibrium.
- Worked example: solved symbolically first (Fv = 2F1), a real check of what would happen if the forces were unequal, and the rounding is explained.
- Scope is within FY4 "kappaleiden vuorovaikutus ja voima sekä Newtonin lait". The sim's model text states its limits: constant friction, no air resistance, no friction at rest, the frictionless surface as a thought experiment, and the minimum arrow length.
