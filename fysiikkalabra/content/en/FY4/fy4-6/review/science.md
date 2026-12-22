VERDICT: PASS
CONTENT-HASH: f48adac10687c616

## Blocking

## Polish
- assets/sims/fy4/fy4-6/sim.js:1121 — The new hinge disc (radius 4U) sits at the foot of the plank, on top of the start of the dashed horizontal reference line and the angle arc's vertex. It does not hide the 90 px arc, but at small angles the vertex is harder to see. — Optional: draw the hinge before the angle arc and the dashed line, or make it slightly smaller.

## Checked
- Read the whole packet: course goals and contents, the slot, the glossary, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the screenshot list, the guardrails and docs/force-diagrams.md.
- The sim.js diff (`git diff origin/main...HEAD`), judged from the source file. Only drawing changed. `model()`, the controls, the adapter, `simState` keys and every text are the same as before.
- arrow(): it now draws through the canvas context in a frame rotated along the arrow. The tip stays at `L` (= |vec|·S), as before, so the force lengths are still to scale. A force still has a filled red head and a solid shaft, a component a dashed line with an open head, and velocity a thin blue arrow beside the box. In both screenshots G ≈ N ≈ 165 px and F_μ ≈ 29 px at 10° and 2.0 kg, which matches S = 8.4 px/N.
- The graph still uses a filled point for rest and a ring for sliding, which agrees with the sim note and sim-spec. The new halo marks only the current angle.
- The new shadows, the plank shadow, the post gradient and the box shadow are decorative. None of them looks like a force or a vector.
- Recomputed in one script, against the lesson-answers.py output, with matching results:
  - worked example: 48.0 N and 1.48 m/s²;
  - sim friction at 10°, 20° and 26°: 3.41, 6.71 and 8.60 N; sliding friction at 27°: 5.24 N;
  - the box is at rest at 26° and slides at 27°, so μ0 = tan 26.5° = 0.4986, and the sin/cos mistakes are 0.446 and 0.895;
  - a(35°) = 3.216 m/s² for all three masses;
  - spring-balance data: μ = 0.350 (the F/m mistake gives 3.44);
  - siirto: 20.31 N, with mistakes 75.8 and 78.5 N;
  - check-2: tan 17° = 0.3057;
  - check-3: T = 113.2 N;
  - Moon: 97 N.
- The graph's y range (YR) covers the largest static friction for every mass and surface: kumi at 2, 3 and 4 kg gives 12.3, 18.4 and 24.5 N.
- The friction-graph figure is to scale: 50 N at y = 108.5 and 35 N at y = 166.
- The worked-example diagram and the voimakuvio blocks in the solutions (19.62/17.56/8.754 and 9.81/9.381/2.868) agree with the model.
- In inquiry.json each prediction has exactly one correct option, and the distractor feedback is right. The experiments lock the right parameters, and `simState` gives Gx, N, Fmu and a.
- Conditions on N = mg cos α are stated wherever the formula appears. Friction is named per the guardrails: sliding friction, and maximum (fully developed) static friction.
