VERDICT: FAIL
CONTENT-HASH: 0c5ee2cf166063fd

## Blocking
- **A** assets/sims/fy4/fy4-17/sim.js, `situation()`, `const y0 = …, vv = …` (this change) — the velocity arrow is clamped to the room left in the tank, so it shortens as the cube nears the bottom although the speed grows. Steel, 1.0 dm³, water: v 0.67 → 1.43 m/s, arrow 248 → 32 px. Aluminium (exp-2) sinks at a nearly constant 0.74 m/s while its arrow shrinks 233 → 35 px. No reading gives v, so the arrow is the only evidence, and it says the cube brakes. — Make the length depend on |v| only: a smaller scale with a fixed maximum, anchored where that maximum always fits.
- **A** sim.js, `diagram()`, labels — on the English page the free-body diagram names the forces $\overline{F}_\text{noste}$, $\overline{F}_\text{p}$ and $\overline{F}_\text{v}$, but the readings and `model` box say $F_\text{buoyancy}$, $F_\text{rod}$ and $\overline{F}_\text{d}$. The checklist requires names in text and figure to match, and $\overline{F}_\text{v}$ invites reading velocity as a force. Older than this change. — Take the three labels from lang/<lang>.json.

## Polish
- inquiry.json siirto — the load's own buoyancy is neglected; "the load stays above the water" would state it. "A third of a cubic metre of water weighs about 300 kg": the volume is $0.300\,\text{m}^3$, and the mass is 300 kg.

## Checked
- One script, own formulas beside lesson-answers.py: weights 4.41 / 6.38 / 9.00 / 26.5 / 76.5 N; 9.81 N; rod −5.40 and 66.7 N; 57.6 %; 89.9 %; 133 N; 6.40 cm; 288 kg; 0.320 dm³; 2.65 / 0.981 / 1.67 N; 0.886 N. All agree.
- Sim motion re-integrated for seven settings; N = G − F is right. Steel run in the browser: N 66.7 N at rest.
- Figures: force lengths to scale (37 %, equal, 1/0.6); 60 % and 64 % submerged; each wrong check-1 diagram has one error.
- Archimedes' principle, its cause, floating and submerged cases, air and mean density: right, conditions stated. "Less dense one rises" is right.
- Each choice has one correct option with right feedback; experiments isolate their variable, and simState gives the keys.
