VERDICT: PASS
CONTENT-HASH: 21e75df646b8cc99

## Blocking

## Polish
- lesson.md, figure `hero` — the straw is drawn from the side with a sideways gap at the surface; that offset comes mostly from the curved glass side, while the text explains the view obliquely through the water surface, where the straw looks bent at the surface with deeper points raised more — when the figure is next redrawn, show the view from obliquely above, or a kink instead of a gap.
- lesson.md, "Osittainen heijastuminen" — "Siksi järven pinta peilaa iltaisin rannan puut": the reason given is the grazing viewing angle, not the time of day — drop "iltaisin" or say "kun katsoo loivasti pinnan yli".
- inquiry.json, `ennuste-1`, option 4 feedback — "kokonaisheijastus", elsewhere "kokonaisheijastuminen" — use one term.
- inquiry.json, `mittaus` solution — "asteen lukemavirhe": angles read to the nearest degree have a reading uncertainty of about half a degree — "lukemaepävarmuus" (guardrails, measurement terms).

## Checked
- All lesson and inquiry numbers below recomputed with own formulas and compared with lesson-answers.py: no differences.
- Worked example 38.0°, 2.26e8 m/s; predictions 28.9°, 22.1° to 40.6° (1.84-fold), limit 48.8°.
- koe-2: 35.2, 30.9, 30.3, 18.5°; both experiments vary one parameter and lock the others.
- Acrylic fit from the table: A = 1.4895, B = -0.0041, dA = 0.0162; speed 2.01e8 m/s.
- siirto 41.7° (25.9° in glass), oil 1.47, exit ticket 50° and 1.33; the listed mistakes match their feedback.
- Simulation in the preview: 200 states (all material pairs, eight angles) agree with Snell; no refracted ray exactly when sin α₂ > 1; R + T = 100 %.
- Same material on both sides: R = 0, and β is left out of the readout. The Fresnel formula (same in sim.js and lesson-answers.py) matches an independent form at air-water 0, 40 and 80°; the sim shows 2.0 % and 2.4 % at 0 and 40°.
- "Larger angle, larger reflected share" holds for unpolarised light at all sampled angles for the air-to-material pairs and water to air.
- Figures: wavefront spacing and tilt, apparent depth (meeting point computed from the two refracted rays), graph and fit read from code and captures; the four option figures show the stated cases.
- Conditions stated: Brewster and total reflection exceptions, 589 nm, no absorption, angles from the normal; scope stays in FY7.
