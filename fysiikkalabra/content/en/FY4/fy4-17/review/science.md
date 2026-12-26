VERDICT: PASS
CONTENT-HASH: 40ef4abccdadd3aa

## Blocking

## Polish
- lesson.md:241 (worked example) — h = 6.40 cm holds only if the cube floats upright; a free uniform cube of density 640 kg/m³ would tilt — add "with its top surface horizontal" (and "the cube stays upright" to the simulation's model box, inquiry.json:137).
- lesson.md:103 — "if the buoyant force is smaller than the weight, the body sinks": a wooden cube released at the surface also starts downwards but ends up floating — say "smaller even when the body is completely under water".
- inquiry.json:529 (siirto) — 282 kg assumes that the load itself displaces no water — add "the load stays above the water".
- exit-ticket.json:9 — "the weight of the balloon" — say "the balloon and the gas in it", as the theory does.
- lesson.md:105 (`ydin`) — the acceleration arrows are 40 (aluminium) and 36 (wood) units, but the values are 0.63g and 0.67g; only the forces are said to be to scale — make the wood arrow slightly longer.

## Checked
- Hash the same at the start and at the end.
- Live simulation at 1280 px, 165 runs (all substances and liquids; held at 0, 5, 15 cm for all three volumes; released from 0 and 30 cm for 1.0 dm³): G, buoyant force, rod force, normal force, displaced volume and fraction match my own formulas; the sampled moving states satisfy F_buoyancy + F_d − G = ma.
- Arrow rule read in the code and seen for steel in mercury, steel in water and pine on the rod: directions right, shortened arrows marked, equilibrium arrows add up.
- Experiments isolate the varied parameter; feedback values agree with the simulation (4.41, 9.81, 26.5, 76.5, 4.91 N; 45.0, 91.7, 57.6 %).
- Recomputed: example 0.640 and 6.40 cm, siirto 282 kg, check-2 320 cm³, check-3 1.67 N, person in air 0.89 N, iceberg 0.90; the listed mistake values are right.
- `noste`, `ydin` forces, `kaava`, `esimerkki` and the result figure measured from the SVG: to scale.
- Check-1 options seen: one correct, one error in each wrong one, feedback right; check-3 model diagram judged from its figure code.
- Conditions stated: liquid at rest, constant density and g, fully submerged, start of motion, added mass; inside FY4 scope.
- Predictions, revision, conclusion and exit ticket: one correct option each, physics consistent with the theory.
