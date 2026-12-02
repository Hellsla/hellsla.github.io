VERDICT: PASS
CONTENT-HASH: fa6b1da7736915ff
Mode: audit (full)

## Blocking

## Polish
- Minor (B) — content/en/FY3/fy3-9/lesson.md:12 — "they hit the walls twice as often": when the cylinder is shortened, the side walls get the same number of hits per second over half the area. The figure (piston and bottom) and check-1 ("per unit area of wall") say it correctly. — Write "hit each square centimetre of the walls twice as often".
- Minor (A, wording) — content/en/FY3/fy3-9/lesson.md:56 — caption "Helium fills only the top of the balloon, because the gas expands as the outside pressure falls while the balloon rises" reads as if the expansion caused the partial filling on the ground. The fi-easy caption is fine. — Write "is filled only partly, so that the gas has room to expand as the outside pressure falls while the balloon rises".
- Minor — content/en/FY3/fy3-9/inquiry.json:289 — the syringe table is invented example data, but `"source": "simulated"` labels it as model output (the text and source_note say it is invented). — Use the example/invented source category.
- Minor — sim readout on the English page (capture fy3-9-exp-exp-2-390-2.png: "50,0 ml/293,15 K = 0,1706 ml/K") uses decimal commas, while every English text and table uses points. This is the shared `tx()` formatter in lessons/FY3/fy3-9/sim.js. — Format by language.

## Checked
- One script recomputed all the inquiry numbers, the worked example, siirto, check-2, the exit ticket, check-c2 and kertaus; everything agrees (V₂ = 1.036 l, 60.2 ml, 0.171 ml/K = 1/293, the syringe pV 5040 against 5430, 1.07 l, 120 kPa, 160 kPa).
- Figure boyle-graphs is to scale (pV = 1980–2005 kPa·ml from the pixel positions). The absolute-zero figure: V/T and p/T are constant and the lines pass through the origin.
- sim.js implements pV/T = constant in all three modes. simState and the adapter give `p`, `constant` (kPa·ml→J ×10⁻³), `T`, `Vgas` and `VperT` at the initial values of exp-1 and exp-2. Each experiment locks the mode (and Tc in exp-1), so only the varied parameter changes.
- The model and calc boxes say that the numbers are model values. Pred-3 feedback and the conclusion say the sim does not prove the law.
- Conditions are stated: fixed amount of gas, isothermal, total rather than gauge pressure, dilute gas, kelvins, and condensation before 0 K.
- Every prediction, check and error item has exactly one correct option. The distractor feedback is right.
- The micro explanation keeps speed (T) and collision rate (V) apart and introduces no harder hits under isothermal compression.
- Within FY3 scope. The γ = 1/293 link to the chapter *Thermal expansion* is right and says γ depends on the starting temperature.

## Scores
- 1 Physics and mathematical correctness: 4. Everything recomputes; two Minor wording imprecisions (wall hits, caption causality).
- 6 Internal consistency (physics): 4. Theory, summary, sim boxes and feedback agree. The minor points are the source label and the sim's number format.
- Findings: Critical 0, Major 0, Minor 4.
