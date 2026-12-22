VERDICT: PASS
CONTENT-HASH: 83b3326dfe3c6071

## Blocking

## Polish
- assets/sims/fy4/fy4-13/sim.js:1061 — the number of steel blocks on the cart (0–3) follows the m1 choice, but the block count is not proportional to the mass (0.30 kg gives an empty cart, 1.5 kg gives three blocks). Nothing in the sim claims the drawing is to scale, so the picture is not misleading. A short note in the model box ("the drawing is not to scale") would make that explicit.

## Checked
- Read the whole packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails and docs/force-diagrams.md. Ran `git diff origin/main` on sim.js. Hash 83b3326dfe3c6071 at the start and at the end.
- The diff touches drawing code only: `physics()`, `tEnd`, `simState`, the force-diagram scale S, `arrow()`, `cartDiagram`/`hangDiagram` and the readout are unchanged. Model: karry a = m2g/(m1+m2), T = m1a; kaksi a = |m2−m1|g/(m1+m2), T = 2m1m2g/(m1+m2). Both match the lesson and sim-spec.
- New visuals are kinematically right. The pulley spokes turn by sp/PR and the wheels by sp/8, clockwise on screen, which is correct for the cart moving right, for m2 going down (dir = +1), and reversed for dir = −1. The string's arc stays on the pulley rim (TOP−29 = PYC−PR). Bodies stay above the floor at the full 0.60 m run in both situations.
- v and a are drawn as thin blue and orange arrows with open heads on a white edge, in the situation picture only, never on the FBD rectangles. Forces stay solid red with filled heads, and the a arrow appears only after release.
- One Python script recomputed every number with my own formulas and set them beside lesson-answers.py. All agree: pred-1 3.27/1.64 N, pred-2 3.68 N, exp-1 2.45/3.27/3.68 N and q 1.635 N, exp-2 q 0.736 N, aineisto 3.265 N and its 1.63 mistake, example 2.80 m/s² and 4.20 N, siirto 0.307 kg and its mistakes 0.245 and 0.203, check-1 3.27, check-2 3.363 with its mistakes 7.85, 5.61 and 4.48, check-3 3.27 m/s² and 5.23 N, and the exit-ticket item on doubling m1 (T rises from 2.45 to 3.27 N).
- Experiments: exp-1 locks tapa and m2 and varies m1. exp-2 locks tapa and m2, and simState gives G1, T and a, including m1 = 1.0 kg (dir = −1) and equal masses (a = 0).
- Predictions and checks: each has exactly one correct option, and every distractor's feedback gives the right reason. The T1/T2 not-a-third-law-pair argument is consistent across theory, review item, misconception, summary and exit ticket.
- FBD checklist on the figures tilanne, atwood, esimerkki and virhe and on the sim diagrams: right interactions, N = G1, T1 = T2, the net force along a, no third-law pair in one diagram, no point-particle diagram.
- Screenshots viewed: sim at 1280 px and the exp-2 setup at 390 px. Labels are readable, the page is in English and the decimal sign is a point.
