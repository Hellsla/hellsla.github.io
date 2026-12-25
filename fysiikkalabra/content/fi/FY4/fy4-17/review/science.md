VERDICT: PASS
CONTENT-HASH: 18fc366f5099614c

## Blocking

## Polish
- inquiry.json:529 `siirto` — 282 kg assumes that the load itself displaces no water — add "kuorma on kokonaan veden pinnan yläpuolella".
- sim.js:105 `tl_lepaa` — before Käynnistä a cube about to be released reads "levossa" while the readout shows ΣF = −6,38 N — say "lähtötilanne".
- exit-ticket.json:7 — "pallon paino" should say that the gas inside is included, as the helium balloon in lesson.md does.
- sim.js:217 — the arrow scale is divided by V and changes with the liquid, so the arrows do not grow when V doubles and arrows of different liquids are not comparable — say in the model box that the scale is the same only between materials.
- lesson.md:103 `ydin` aria-label — the "just after release" condition is given only for the rising body; the visible text now gives it for both — add it for the sinking body.

## Checked
- Hash the same at the start and the end.
- Previous Blocking fixed: lesson.md:101 names the liquid's resistance and says that the figure's diagrams show the moment just after release.
- All numbers recomputed with own formulas in one script: example 6.40·10⁻⁴ m³, 0.640, 6.40 cm; `siirto` 282 kg; `check-2` 320 cm³; `check-3` 2.65 / 0.981 / 1.67 N; person in air 0.89 N against 687 N; iceberg 0.90.
- Simulation run in the browser: exp-1 to exp-4 give the G, F_noste, F_p, N and shares quoted in the feedback; each setup isolates its varied parameter.
- Simulation dynamics: signs, resistance against the velocity, equilibrium and bottom force right; the model's limits are stated.
- Changed velocity arrow: proportional to v; the largest speed seen (1.3 m/s) is well under its 4.5 m/s limit.
- Predictions and checks: exactly one correct option each; distractors wrong, feedback physics right.
- Figures `noste`, `ydin`, `kaava`, `esimerkki-tulos`: arrow lengths and submerged shares to scale.
- Force diagrams check-a to check-d and `malli-lanka`: forces, directions, lengths right; each wrong option has one error.
- Archimedes' law, floating condition, depth independence and added-mass remark: conditions stated, within FY4 scope.
