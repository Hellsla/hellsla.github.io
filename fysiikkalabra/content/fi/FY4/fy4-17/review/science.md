VERDICT: PASS
CONTENT-HASH: 5c03295db3cfdfe1

## Blocking

## Polish
- exit-ticket.json (Ilmapallo leijuu) — "pallon paino" should include the gas inside, as the theory does ("pallon ja heliumin paino yhteensä") — write "pallon ja sen sisällä olevan kaasun paino".
- lesson.md (Esimerkki, task text) — h = V_syrj/L² assumes the cube floats with its bottom face horizontal — say so in the task.
- inquiry.json `siirto` — 282 kg assumes the load itself displaces no water — say that the load stays above the surface.
- sim.js `tl_lepaa` — before Käynnistä the readout says "levossa" beside ΣF = −6,38 N — say "lähtötilanne".
- sim-spec.md — still says all arrows are "samassa mittakaavassa" — add the exception for arrows with the break mark, as in the howto.

## Checked
- Hash the same at the start and the end.
- Previous blocking 1 corrected: the arrow scale is now fixed per material, liquid and volume. A port of `fitArrows` over all 15 material–liquid pairs, 1001 buoyancy values each: the F_noste arrow never shortens as the force grows, and held or settled arrows add up.
- Previous blocking 2 corrected: the unconditional "samassa mittakaavassa" is gone from the lead and the note; the howto explains the break mark and when lengths may be compared.
- Recomputed with own formulas: worked example, `siirto`, `check-2`, `check-3`, person in air, iceberg, steel in mercury; all agree.
- Simulation run in the browser (1280 px): exp-1 (five materials), exp-2 (pine, ice, aluminium), exp-3 (0, 5, 10, 20 cm) and exp-4 (three liquids) give the values quoted in the feedback; each setup isolates its varied parameter.
- Simulation code: buoyancy from the submerged volume, signs, drag, N and equilibrium right; limits stated in the model box.
- Sim force diagrams seen for steel held in water and steel floating in mercury: directions, application points and break marks right.
- Predictions, experiment questions and checks: exactly one correct option, distractors wrong, feedback physics right.
- Figures `noste`, `ydin`, `kaava`, `esimerkki`, `esimerkki-tulos`: lengths and shares to scale, forces agree with the motion; each wrong `check-1` figure has one error.
- Theory, summary, model answers and exit ticket agree; conditions of depth independence, F_noste = G and the release equation are stated.
