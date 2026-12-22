VERDICT: PASS
CONTENT-HASH: 0a5de7e2a45b7e24

## Blocking

## Polish
- assets/sims/fy4/fy4-17/sim.js:184 (vArrow call) — the velocity arrow's length is `v·100·px·0.6` with no cap. A sinking steel cube (terminal speed in the model about 1.7 m/s) gets an arrow of about 775 px. It runs through the tank floor and off the canvas, so the open head that shows the direction never appears (same before this change; capture extra-…-jalkeen-teras-uppoaa-1280). This is not a physics error, but the student cannot read the direction — cap the length at the room left below or above the cube, e.g. `Math.sign(vv)·Math.min(|vv|, room)`.
- assets/sims/fy4/fy4-17/sim.js:219–227 — the canvas symbols are hard-coded `F_noste`, `F_p`, `F_v`. On the English page the text, the Mallin oletukset box and the experiment columns say `F_buoyancy`, `F_rod`, `F_d`, so the names in the figure do not match the text (checklist item 3). The physics is the same, so this is a translation and notation fix — take the subscripts from `lang` (pre-existing).
- assets/sims/fy4/fy4-17/sim.js:1318 (packet) — the tint over the submerged part makes a cube in mercury look as if it is seen through the liquid. Mercury is opaque. This is only decoration and leads to no wrong physics, so it is acceptable; a short note in the model box would be enough if wanted.

## Checked
- Hash 0a5de7e2a45b7e24 at the start and the end. The diff from origin/main touches only drawing code in sim.js: no line of geom/buoy/update/advance/settle/simState changed. The model is the same: buoyancy from the submerged volume, damping critical-ish (ζ = 0.7), a floating cube set to the equilibrium depth ρ_body·L/ρ_liquid.
- New drawing in the after-captures: the mercury level fraction is 88/152 = 0.58, which matches 57.6 %. The submerged tint spans exactly from max(top, surface) to min(bottom, floor). The velocity arrow is blue with an open head and sits beside the cube. The force diagram is unchanged.
- One script recomputed all 41 lesson-answers.py values with my own formulas, and all agree. It also checked mercury at full submersion, 133 N.
- Figures to scale: in ydin the aluminium F/G is 29.5/80 = 0.37 (1000/2700), the rising wood 80/48 = 1/0.6, the floating one equal. kaava has 60/100 below the surface, esimerkki-tulos 80/125 = 0.640. The voimakuvio fences (2943 N, 3.139 N) are correct.
- Theory: the mechanism (pressure difference, side forces cancel), the replacement-lump argument for Archimedes' principle, the conditions (liquid at rest; F_b = G only at rest with no other force; independence of depth only when fully submerged), the air values (0.886 N vs 687 N), the helium balloon F_b = G + N, the ship's mean density.
- inquiry: exactly one correct option in kertaus, pred-1–3 and exp-1–4. Every distractor's feedback is right physics with the model's numbers.
- Experiment setups: exp-1 at 15 cm is fully submerged; exp-3 gives 0/5/10/20 cm → 0, 4.91, 9.81, 9.81 N; exp-2/4 settle to FnS/VsS/fracS/NS. Each varies only its parameter.
- siirto 288 kg (limit exact), check-2 0.320 dm³, check-3 T = 1.67 N, with the arrow-length criterion consistent. Mistake values are right.
- check-1 option figures (fig-24…27): one error each as their feedback states. The model answer and exit ticket (0.90 of an iceberg below sea level) are consistent with the theory.
- Scope: buoyancy belongs to fy4-17 by B 321; the worked example is solved symbolically first, with three significant figures justified.
