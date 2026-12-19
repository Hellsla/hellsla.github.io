VERDICT: PASS
CONTENT-HASH: dbc56a9d19de4a12

## Blocking


## Polish
- (none)

## Checked
- sim.js diff vs origin/main: only drawing changed (background and vignette gradients, screen, laser and grating shading, beam glow and core, spot halo); `state()`, the orders, `x = L tan θ`, the on-screen test `x ≤ 0,90 m`, the 160 px/m scale and `simState` are untouched. The inner `sg` (±1) in the ray loop shadows the new gradient `sg`, so the side choice still works.
- Off-screen rays: lower edge now `(p.__H || 400) − 14`, same as the canvas height H (400/450); extra-…-jalkeen-N1000-L2-390 shows the ±1 rays of 1000/mm, 650 nm, L = 2,00 m (θ₁ = 40,5°, x₁ = 171 cm, off the screen) symmetric to the canvas edges, where the old capture stopped the lower ray short. Faint rays still end at the screen line, so no off-screen spot is suggested.
- Captures after the change agree with the model: default 300/mm, 650 nm, 1,00 m gives spots at 0, ±19,9, ±42,4, ±72,1 cm and four faint rays (k = ±4, ±5); 600/mm, 450 nm, 0,50 m gives ±14,0, ±32,1, ±69,1 cm with no faint ray (k_max = 3). Halo and glow are faint; the spots still read as sharp.
- Sim model box states the limits (perpendicular incidence, one wavelength, brightness illustrative, slit width left out, model values).
- One script recomputed every number of lesson.md, inquiry.json, lesson-answers.py and the exit ticket: 14,5°; d/λ = 2,56; 18,6°/33,7 cm; 6,9°/12,1°; third-order violet 21,1° < second-order red 24,8° (overlap); example 11,20°, 647 nm, tan-version 660 nm; koe-1 11,24/22,95/40,54°, 19,9/42,4/85,5 cm, d sin θ₁ = 650 nm, tan mistake 705,9; koe-2 15,66/18,61/22,95°, mistake 17,70°; koe-3 x₂ stays on the screen (84,7 cm at 2,00 m); mittaus 532,7 nm, range 529,7–535,8, k = 1 526–536, mistakes 1065/932/562; virhe 3,9·10⁻⁴, 0,022°; DVD 61,45°, CD 23,97°, tan 41,3°, k = 2 sin 1,76; Na 36,09°/17,13°; exit 4,00 µm. All match.
- Experiments: each locks the other two parameters and the measured keys (theta1, x1, x2) are in simState at the initial values.
- Predictions: exactly one correct option each; distractor feedback names the right mechanism (spacing d, not number of slits; path difference vs prism dispersion).
- Geometry figure: Δs on the upper ray's segment, as the alt text says.
- Hash dbc56a9d19de4a12 at start and end.
