VERDICT: PASS
CONTENT-HASH: f4bd7953762fd9f4

## Blocking

## Polish
- assets/sims/fy4/fy4-6/sim.js:1184-1190 — the force arrowhead now gets a white outline 2.8 U wide, so the white edge reaches about 1 U past the tip at (x2, y2). The red tip is still at scale × force, so the lengths are right and this is not a finding. If arrows are ever measured off the canvas, measure to the red tip.
- assets/sims/fy4/fy4-6/sim.js:1233 — the grey halo for the current angle (22 U) sits over the trail points next to it. Points drawn while sliding are hollow rings and can look fainter under the halo. This is taste only.

## Checked
- The whole packet: course goals, contents and scope, slot, glossary, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, the whole sim.js, the guardrails, the force-diagram rules and the report format.
- `git diff origin/main...HEAD -- assets/sims/fy4/fy4-6/sim.js`: drawing only. Changes are the backgrounds, shadows, post, hinge, plank and box gradients, the velocity arrow on a white edge, the panel shades, the trail and halo styling, and the force arrowhead redrawn on drawingContext. `model()`, `simState`, the adapter, the controls, the texts, the scale S and the arrow vectors are unchanged.
- New `arrow()`: the shaft runs to L − 0.8H and the filled head tip is at L = |vec|·S, the same as before. The label is still placed at (x2, y2). Forces stay solid red with filled heads, components stay dashed with open heads, velocity stays thin and blue and stays in the situation picture.
- Local names: `cv`/`c` in `situation()` and `c` in `arrow()`/`shade()` are scoped separately and nothing collides with the model variables.
- One python script (scratchpad fy46/chk.py) recomputed 29 values with my own formulas and compared them with lesson-answers.py: all agree (worked example 48,0 N and 1,48 m/s²; sim 3,41/6,71/8,60/5,24 N and 3,22 m/s²; μ0 = 0,499; data μ = 0,350; siirto 20,3 N; check-2 0,306; check-3 113 N; Moon 97 N).
- Sim model: puu rests at 26° and slides at 27° (tan⁻¹0,50 = 26,6°). The muovi and kumi slip angles are 16,7° and 38,7°, both inside 0–45°. exp-1 and exp-2 lock the right parameters, and simState gives Gx, N, Fmu and a.
- Screenshots fy4-6-sim-1280.png and fy4-6-sim-390.png (α = 10°, 2 kg): G ≈ 165 px and N ≈ 162 px at S = 8,4 px/N. F_μ is short and points up the slope from the uphill corner, and the box is a rectangle. Both match the lesson's model.
- Force-diagram checklist for the sim diagram: weight from the centre, normal force from the bottom face perpendicular to the plank, static or kinetic friction along the slope at the outline, no velocity drawn as a force, components not double-counted.
- Inquiry options, feedback, numeric answers, mistakes, the explain models and the exit ticket agree with the theory, and exactly one option is correct in each choice item.
- Hash run at the start and at the end: unchanged.
