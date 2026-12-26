VERDICT: PASS
CONTENT-HASH: 89cf3e870778cf37

## Blocking

## Polish
- lesson.md:239 (worked example) — the depth 6.40 cm holds only if the cube floats upright; a free cube of density 640 kg/m³ would in fact tilt — add "with its top surface horizontal" (and "the cube stays upright" to the simulation's model box, inquiry.json:137).
- lesson.md:101 and 334 — "if the buoyant force is smaller than the weight, the body sinks": a wooden cube released at the surface also starts downwards but ends up floating — say "smaller even when the body is completely under water".
- inquiry.json:529 (siirto) — 282 kg assumes that the load displaces no water itself — add "the load stays above the water".
- exit-ticket.json:7 — "the weight of the balloon" in the answer — say "the balloon and the gas in it", as the theory does.
- lesson.md:103 (`ydin`) — acceleration arrows are 40 (aluminium) and 36 (wood) units, but the values are 0.63g and 0.67g — make the wood arrow the longer one.

## Checked
- The lesson changed during the review (packet 0aa96cde555b4144, now 89cf3e870778cf37: arrow rule in sim.js, simulation lead, legend); the diff was judged and the checks rerun on this version.
- Previous blocking item (arrows of steel in mercury) is fixed: over 2790 cases at rest (all substances, liquids, volumes, depths, both layouts) a port of the arrow rule keeps the arrows' order and zero sum.
- Resistance arrow during motion never exceeds the room in my own integration.
- Live simulation, 195 runs (held at 0, 4, 15 cm; released from 0 and, for 1.0 dm³, 30 cm): forces and settled fractions match my own model.
- Experiment setups isolate the varied parameter; table and feedback values agree, including 4.91 N at 5 cm.
- All numbers recomputed: example, siirto 282 kg, check-2 320 cm³, check-3 1.67 N, person in air, iceberg; mistake values right.
- Pressure figure, `ydin` forces, `kaava`, result figure: to scale.
- Check-1 options: one correct, one error in each wrong one; model diagram of check-3 right.
- Conditions of Archimedes' principle, floating, depth and added mass stated; inside FY4 scope.
- Predictions, revision, conclusion and exit ticket: one correct option each, feedback physics right.
