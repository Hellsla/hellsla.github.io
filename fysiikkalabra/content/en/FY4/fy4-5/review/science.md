VERDICT: PASS
CONTENT-HASH: deae64720f3f90de

## Blocking

## Polish
- assets/sims/fy4/fy4-5/sim.js:156–164 — the new white edge on force arrows also lies over the rectangle where N runs up through it from the bottom surface; harmless (same as before, only more visible), so no action needed unless the figure review minds it.

## Checked
- Read the whole packet: course goals, central contents and scope, slot, glossary terms, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, screenshot list, guardrails and docs/force-diagrams.md.
- `git diff origin/main...HEAD -- assets/sims/fy4/fy4-5/sim.js`: only drawing changed (sky, hills, spruces, ice, shadow, runners, boards, rope/handle look, mitten, velocity-arrow halo, panel edge, rectangle gradient, arrow drawing with canvas paths). `forces()`, controls, adapter, `simState` and readout did not change.
- New `arrow()`: the tip is still at distance L = |F|·S from the tail, so lengths stay to scale (S = 0.34 px/N). A push still ends at the handle corner. Components are still dashed with open heads, and velocity is still thin, blue, open-headed, beside the sled in the situation picture only.
- Sim model: N = G ∓ F sin α, a = F cos α / m, no friction. The 150 N, m ≥ 20 kg limit keeps F sin α ≤ 0.75 G, so the sled never lifts off. The model box states these limits.
- One script recomputed every number: worked example (a = 2.961 m/s², N = 71.83 N, T_y = 45.9 N, 5.46 m/s² without friction), exp-1 (F_y = 50 N, N₃₀ = 146.2 N, F_x = 86.6 N, a = 5.0 and 2.5 m/s²), pred-1 and pred-2 feedback, interpret (4.886 N, mistakes 5.9 and 6.9 N, friction 1.73 N), siirto (22.62 N; 19.62, 16.62 and 3.0 N), check-2 (51.22 N; 39.24, 61.05 and 102.4 N), check-3 (52 N, 147.7 N). All agree.
- Exactly one correct option in kertaus, pred-1, pred-2, exp-2, virhe, hissi and check-1, and each distractor's feedback is physically right.
- exp-1/exp-2: F, m and situation are locked and only α varies; simState gives N, Fx and a at those values.
- Screenshots sim-1280 and exp-2-390-1: readouts match the model (a = 4.33 m/s² at 30°; N = G at 0°), and the arrows are proportional.
- Force-diagram checklist on the worked-example SVG and on the sim: object a rectangle, correct directions, no third-law pair, no velocity drawn as a force, components dashed.
- Hash the same at the start and at the end.
