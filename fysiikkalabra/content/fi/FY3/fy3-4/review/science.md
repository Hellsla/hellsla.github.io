VERDICT: PASS
CONTENT-HASH: 1c5d9ee7f99c8ebf

## Blocking

## Polish
- lessons/FY3/fy3-4/sim.js:940–949 (water) — the vertical shading (tone 1,3 at the surface → 0,74 at the floor) changes the colour more than the whole density range 700–1300 kg/m³ does (about 70 vs 30 colour units), so the bottom of the 720 kg/m³ pool is darker than the top of the 1240 kg/m³ pool. Since the darkness also stands for density, a student could read it as "the liquid is denser deeper down", against the model box ("yhtä tiheää kaikkialla"). This is C (real water does look darker with depth, as in the hero and scene pictures), but consider a weaker gradient, e.g. 1,1 → 0,9.
- lessons/FY3/fy3-4/sim.js:953–954 — at h = 20 m the gauge's centre is on the floor line, so the new floor slab shows half the gauge inside the floor. This was there before; it is only more visible now. Consider clamping the drawn gauge to TANK.bottom − 10. This is drawing only.

## Checked
- `git diff origin/main -- lessons/FY3/fy3-4/sim.js`: only drawing changed (backdrop, water, tank, gauge, grect, arrow edge, line glow, point halo). The physics (P0, G, slope, pOver, pTotal, ratio), simState, simDebug, the controls, the adapter, the label texts and positions and the arrow length L = 8 + 20·p/360 are unchanged.
- Captures 20 m/1240 (344 kPa = 101 + 243,3 ✓), 3 m/720 ylipaine (21 kPa = 21,2 ✓; line ends at 141 kPa at 20 m ✓) and 0 m/1000 (101 kPa ✓). The arrows still grow with the total pressure and point inward from all sides. The floor arrow is still left out at 20 m.
- The point's halo and the line's glow are faint. They do not read as a measurement range and do not move the point off the line.
- Light shafts, the floor slab, the metal-rim gauge and the white card make no physical claim.
- I recomputed with my own formulas in one script: kertaus 29 430 N / 305,8; pred-1 150,05 → 199,1 kPa (49 → 98); pred-2 121,6 kPa and 222,6 kPa (+11,8 %); exp-1 9,81 kPa/m (mistakes 9810, 19,9); worked example 117 720 Pa, 218 720 Pa, 1765,8 N; virhe 29,4 kPa; siirto 0,757 m (mistakes 10,3, 0,000757); check-2 891,9 → 890 (mistakes 2179, 0,892); check-3 29,4 kPa and 1,77 N; exit ticket 49 / 150 kPa; dam at 30 m 294 kPa. All agree.
- The pressure-depth figure is to scale: p₀ at y 194,6 and 199,1 kPa at y 106,8, matching the drawn 194,5 and 106,5.
- Every prediction has exactly one correct option, and every distractor's feedback names the right mechanism (the constant term p₀, the heavier column, area cancelling).
- exp-1 locks ρ and varies h; exp-2 locks h and varies ρ. simState gives pOver and pTotal at those values.
- Models and conditions are stated: liquid at rest, uniform density, incompressible, p₀ fixed. Depth is measured from the surface. Pressure acts in every direction and the force is normal to the surface. Only the overpressure loads the dam and the window.
- Scope is within FY3's "paine ja hydrostaattinen paine". Buoyancy is only mentioned, as something different (pred-2 feedback).
