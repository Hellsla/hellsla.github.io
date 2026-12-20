VERDICT: PASS
CONTENT-HASH: b2aa45f8769ad080

## Blocking

## Polish

## Checked
- Read the whole packet: course goals, scope and the slot, glossary, check results, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails and docs/force-diagrams.md.
- `git diff origin/main...HEAD -- assets/sims/fy4/fy4-5/sim.js`: only drawing code changed (sky, clouds, hills, spruces, ice reflections, shadow, runners, boards, rope and handle look, a mitten, a white edge on the velocity arrow, the panel edge, the gradient on the rectangle, the force arrows redrawn on the canvas context). `forces()`, `simState`, the adapter, the controls, the readout and the label texts did not change.
- The new `arrow()` still puts the tip at `at + vec·S` (the head ends at L, which is the scaled length), so the arrows stay to scale and a push still ends at the handle's corner. The head shrinks only when an arrow is shorter than 17 px, and the tip stays where it was.
- The situation picture stays pictorial. The rope's lighter dashes are brown, in the situation picture and not red, so nobody can take them for components. The velocity is still thin and blue with an open head, beside the sled and never in the force diagram.
- Model: N = G ∓ F sin α, a = F cos α / m, no friction, F ≤ 150 N < 196 N = G at the smallest mass (F sin α/G ≤ 0,76). The sim's model box and calc box state these conditions.
- I recomputed every number in one script: worked example a = 2,96 m/s², N = 71,8 N, T_y = 45,9 N, 5,5 m/s² without friction; exp-1 G = 196 N, N(30°) = 146 N, F_y = 50 N, F_x = 87 N, a = 5,0 and 2,5 m/s²; exp-2 N > G; interpret 4,9 N, mistakes 5,9 and 6,9 N, friction 1,7 N; siirto 22,6 N, mistakes 19,6, 16,6 and 3,0 N; check-2 51,2 N, mistakes 39,2, 61,0 and 102 N; check-3 52 N and 148 N. All agree with lesson-answers.py and the texts.
- The predictions, the Etsi virhe item, the lift item, check-1 and the exit ticket each have exactly one correct option, and the feedback on every distractor is right.
- Force diagrams against the reviewer checklist: the example figure (components dashed, friction from the rear corner, N shorter than G), the exp-1, interpret and check-2 solution diagrams, and the check-3 model answer (N > G when pushing).
- Captures fy4-5-sim-1280.png and fy4-5-exp-exp-2-390-1.png (timestamped after the sim commit): the pull and push diagrams match the readout (N 146 N and 196 N, F at the right corner).
- Hash b2aa45f8769ad080 at the start and at the end.
