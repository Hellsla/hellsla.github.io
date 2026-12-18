VERDICT: PASS
CONTENT-HASH: 7d2bcf62b87109f2

## Blocking

## Polish
- inquiry.json `contribution` — says the law "is discovered from measurements on a cart". The theory and the experiment feedback call the same numbers model values. This is not wrong, because the students do measure in the simulation, but the wording could match the theory's "the simulation's model values".

## Checked
- Read the whole packet: course goals and scope, slot, glossary, lesson.md (theory, the three figures, the worked example, the misconception, the summary), inquiry.json (every activity), lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails and docs/force-diagrams.md with its checklist.
- Diff of sim.js against origin/main: drawing only. model(), pos(), vel(), findEnd(), fit(), restart(), the controls, the adapter and simState did not change. The force arrows are still at S × F (the tip of the new head sits at L = |F|·S), so the diagram's scale and the "pull looks short beside the weight" statement still hold.
- New wheel rotation: rot = x·PX / 5 px radius, so the wheels roll without slipping and turn clockwise when the cart moves right. That is consistent.
- The scale labels now use DEC: the 390 and 1280 px shots of the English page show "1.0 m" and "2.0" (B 489). The Finnish page keeps {,}. DEC is evaluated before draw() runs, so there is no ordering problem.
- One Python script recomputed every number: example G = 4708.8 N, a = 1.023 → 1.02 m/s² up, 10.8 if G is forgotten; experiment 1 gives 1.0 and 2.0 m/s²; experiment 2 gives 2.0 and 1.0 m/s²; experiment 3 gives −2.0 m/s², a stop at 0.75 s, x stays inside the track (max 0.76 m) and v = −0.50 m/s at 1.0 s. siirto 7000 N, with the mistakes 25 200, 5.0 and 13 734. check-2 1.0 m/s² (mistakes 1.67 and 2.33). check-3 1.67 m/s² and N ≈ 11.8 N. Exit ticket ×4. All agree.
- The experiments isolate their varied parameter (locked keys alku, suunta, m / F). simState gives sumFx, a, m and v.
- Predictions, valitse, check-1 and exp-3 question: exactly one option is correct, and each distractor's feedback is physically right.
- Force diagrams: G and N side by side, no motion force, and acceleration and velocity drawn off the body in their own colours. The crane cases agree with the net force pointing along a.
- Hash at start and end: 7d2bcf62b87109f2.
