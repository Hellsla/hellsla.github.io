VERDICT: PASS
CONTENT-HASH: a102e18532ecd6fe

## Blocking

## Polish
- assets/sims/fy4/fy4-5/sim.js:163–164 (`arrow`): the head's white edge, stroked 3 px wide with round joins, reaches about 1,5 px past the tip at L, so a force looks about 1,5 px (≈ 4 N at S = 0,34) longer than it is. If exact length matters, draw the white edge on the shaft only, or pull the head back by 1,5 px.

## Checked
- Read the whole packet: course, slot, glossary, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails and docs/force-diagrams.md with its reviewer checklist.
- `git diff origin/main...HEAD -- assets/sims/fy4/fy4-5/sim.js`: only the drawing changed (scenery, sled and rope styling, white edges, the arrow head). `forces()`, `simState`, the adapter, the controls and the texts did not change.
- Arrow lengths after the change: the tip still sits at L = |vec|·S, the shaft ends at L − 0,8·hl, and the head shrinks for short forces. The scale and the points of application are unchanged.
- In the situation picture, the velocity is still a thin blue arrow beside the sled. The scenery adds no force-like mark. The force diagram still shows only the rectangle and red forces, with no point particle anywhere.
- Recomputed in one script: the worked example (a = 2,96 m/s², N = 71,8 N, T_y = 45,9 N, 5,5 m/s² without friction); exp-1 at 0°, 30° and 60° (N = 196, 146, 110 N; a = 5,0, 4,33, 2,5 m/s²; F_y = 50 N; the mistakes 146 and 87); exp-2 (N = 246 N at 30°); pred-1 and pred-2 feedback (98 N, 50 N); interpret (4,886 N; the mistakes 5,9 and 6,9; F_μ = 1,7 N); siirto (22,62 N; 19,62, 16,62, 3,0); check-2 (51,22 N; 39,24, 61,05, 102,4); check-3 (F_μ = 52 N, N = 148 N). All agree with the lesson.
- The lift-off limit: at most 150 N · sin 80° = 148 N, which is less than G = 196 N, so N > 0 holds for every setting, as the model text says.
- The 1280 px simulation screenshot: the readout G = 196 N, N = 146 N, a = 4,33 m/s² at 30° matches the model, and the arrows are in proportion.
- Correct options, distractor feedback, the exit ticket and the force-diagram checklist all hold (no third-law pair on one diagram, components dashed, equations from the diagram).
