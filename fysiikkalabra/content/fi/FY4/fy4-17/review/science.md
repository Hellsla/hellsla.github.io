VERDICT: FAIL
CONTENT-HASH: 829a629eb2ca1dca

## Blocking
- assets/sims/fy4/fy4-17/sim.js:217 `fitArrows` — A: the arrow of a growing force still jumps shorter (previous finding only partly fixed). The scale switches at F_noste ≈ 18 N. In exp-4 (steel, mercury, 1280 px) the F_noste shaft goes 65.5 → 28 px while the force grows past 19 N. Held in mercury from 1 cm to 2 cm, F_noste doubles (13.3 → 26.5 N) but its shaft shrinks (48.8 → 45.0 px) — choose the branch and its factor once per material, liquid and volume, from the largest possible forces (G and ρ_neste V g), not from the momentary F_noste.
- inquiry.json:135 (lead) and lang/fi.json:1508 `selite` — B: "samassa mittakaavassa" is still unconditional in the visible texts. In exp-1 with steel, which the student is told to record, G is 155 px instead of 332 px while F_noste is at true length: drawn ratio 3.6, real ratio 7.8. Only the closed howto gives the exception — add it to both, for example "samassa mittakaavassa, paitsi kahdella viivalla merkitty nuoli".

## Polish
- exit-ticket.json:9 — "pallon paino" should include the gas inside.
- lesson.md:239 — h = V_syrj/L² assumes that the cube floats with its bottom face horizontal — say so in the task.
- inquiry.json:523 `siirto` — 282 kg assumes that the load itself displaces no water — say that the load stays above the surface.
- sim.js:105 `tl_lepaa` — before Käynnistä the readout says "levossa" beside ΣF = −6.38 N — say "lähtötilanne".

## Checked
- Hash the same at the start and end.
- Previous blocking items on `prior` and on F_noste = G (Yleinen virhekäsitys) are corrected.
- Recomputed with own formulas: worked example, `siirto`, `check-2`, `check-3`, person in air, iceberg, all sim values quoted in feedback; all agree.
- Simulation in the browser: values for exp-1, exp-3 and exp-4, and pine, ice and aluminium in exp-2, are right; each setup isolates its varied parameter.
- Simulation code: buoyancy from submerged volume, signs, drag, equilibrium and N right; limits stated in the model box.
- In water the drawn arrows keep their order and add up at rest.
- Predictions, experiment questions and checks: one correct option each, distractors wrong, feedback physics right.
- Force diagrams: check-1 options carry one error each; `ydin`, `kaava`, `esimerkki` match the motion and equations.
- Figures `noste`, `ydin`, `kaava`, `esimerkki-tulos`: lengths and shares to scale.
