VERDICT: PASS
CONTENT-HASH: 372b620339fb13c4

## Blocking

## Polish

## Checked
- Read the whole packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails, force-diagram checklist.
- Recomputed every number in one script with my own formulas: the cart and weight case a = m2 g/(m1+m2), T = m1 a; the two hanging bodies (Atwood) case a = |m2−m1| g/(m1+m2), T = 2m1m2 g/(m1+m2). Checked pred-1/2, exp-1/2 answers and mistakes, the conclusion's three T values, aineisto (a = 2s/t² → 3,27 N; mistake 1,63 N), the worked example (2,80 m/s², 4,20 N, net force 1,68 N), siirto (0,3073 kg and both mistakes), check-1/2/3 and the exit ticket (T goes from 3,27 to 3,92 N when m1 doubles). All agree within rounding, and the rounding reasons are right.
- sim.js diff against origin/main: only drawing changed (wall, floor, table, rod, pulley spokes, wheels, weights, open-headed v/a arrows on a white edge). physics(), tEnd, the speed scaling, the readout, window.simState, the mass lists, diagrams() and arrow() are untouched.
- The new rotations match the motion: the wheels turn by sp/r and the pulley by ±sp/PR, both clockwise when the string moves over the top towards m2 (canvas y points down). They cannot mislead.
- Velocity and acceleration stay off the bodies, in blue and orange with open heads; forces stay red with filled heads, and each body's force diagram is a rectangle. This follows the force-diagram drawing rules.
- The experiments: exp-1 locks tapa and m2 and varies only m1 (0,5/1/1,5 are in M1); exp-2 locks tapa and m2 and varies m1 (0,3/0,5/1 are in M1). simState gives T, a and G1. For m1 = 1,0 kg > m2 the direction (dir) flips correctly, and for equal masses a = 0.
- The force diagrams: no third-law pair sits on one diagram, T1 = T2, G2 > T for the cart's weight, and the Atwood lengths are right. The example SVG is to scale: G1 66 px, T1 19 px, G2 26,5 px at 4,49 px/N.
- Conditions are stated where they are used: light, inextensible string; light, frictionless pulley; no friction or air resistance; release from rest. The definitions of jännitysvoima and liikeyhtälö match the glossary.
- Every correct option is correct and exactly one per item. Each distractor's feedback is right, including the virhe item (G2 drawn on the cart).
- Screenshots at 1280 px (sim) and 390 px (exp-2): the drawing and the readout match the model values.
