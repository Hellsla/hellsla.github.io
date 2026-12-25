VERDICT: FAIL
CONTENT-HASH: efa8f8a9b188267a

## Blocking
- assets/sims/fy4/fy4-17/sim.js:217 `fitLengths` — A: when arrows are shortened, a larger force can be drawn shorter than a smaller one. Seen in the browser: aluminium held in mercury at 15 cm, F_p = 106 N is 40 px but G = 26.5 N is 115 px; steel held at 2 cm in mercury does the same. In exp-4 (steel, mercury) the F_noste arrow drops from about 116 to 55 px as the force grows past 26.9 N — use a rule that never reverses the order and has no jump, e.g. one common factor for all arrows.
- inquiry.json:135 and lang/fi.json `sims.fy4-17.selite` — B: "samassa mittakaavassa" is stated without a condition, but in exp-1 with steel G is shortened (155 px, true scale 332 px) and F_noste is not. Only the closed howto says so — add the exception for arrows with a break mark to the visible caption and the lead.
- inquiry.json:12 `prior` — B: "Kappale on levossa, kun siihen vaikuttavat voimat kumoavat toisensa" ignores motion at constant velocity — turn it round: "Kun kappale on levossa, siihen vaikuttavat voimat kumoavat toisensa".
- lesson.md:329 — B: F_noste = G "vain, kun kappale on levossa" fails for a ship sailing at constant velocity — for example "kun kappaleella ei ole pystysuuntaista kiihtyvyyttä eikä siihen vaikuta muita pystysuuntaisia voimia".

## Polish
- inquiry.json:529 `siirto` — 282 kg assumes that the load displaces no water — say that the load stays above the surface.
- exit-ticket.json:9 — "pallon paino" should include the gas inside.
- lesson.md:239 — the depth 6.40 cm assumes that the cube floats with its bottom face horizontal — say so in the task.
- sim.js:105 `tl_lepaa` — before Käynnistä the readout says "levossa" with ΣF = −6.38 N — say "lähtötilanne".

## Checked
- Hash the same at the start and end.
- All numbers recomputed with own formulas: example, `siirto`, `check-2`, `check-3`, person in air, iceberg; all agree.
- Simulation run in the browser: exp-1 to exp-4 give the values quoted in the feedback; each setup isolates its varied parameter.
- Simulation forces, signs, equilibrium and bottom force right; only the drawn arrow lengths fail.
- Predictions and checks: one correct option each, distractors wrong, feedback physics right.
- Figures `noste`, `ydin`, `kaava`, `esimerkki-tulos`: lengths and shares to scale.
