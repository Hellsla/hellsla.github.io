VERDICT: FAIL
CONTENT-HASH: 9dfa7aad49ed4b22

## Blocking
- assets/sims/fy4/fy4-17/sim.js:214–219 (`fitArrows`) — A: wrong free-body diagram for steel held partly submerged in mercury. At 1.0 dm³ and depth 4 cm the readings are G = 76.5 N, buoyant force 53.1 N, rod 23.4 N up, but the buoyant-force arrow is drawn longer than the weight, without a break mark, and the arrows up are about twice the weight although the cube is at rest (also 3 and 5 cm, and other volumes). At 2 cm the rod force (50.0 N) is drawn much shorter than the buoyant force (26.5 N). The same code runs while steel settles in mercury in experiment 4. Cause: the buoyant force keeps its true length even when it does not fit beside the third force — use the common factor also when `fn > room / 2` (tested over all substances, liquids, volumes and depths at rest: order and sum then hold).

## Polish
- inquiry.json:529 (siirto) — 282 kg assumes the load itself displaces no water — add "the load stays above the water".
- exit-ticket.json:9 — "the weight of the balloon" — say "the balloon and the gas in it", as the theory does.
- lesson.md:5 (hero) — by drawn area about 22 % of the iceberg is above the water, the exit ticket says about 10 % — make the tip smaller.
- lesson.md:103 (`ydin`) — acceleration arrows 40 (aluminium) and 36 (wood), but the values are 0.63g and 0.67g — make the wood arrow the longer.

## Checked
- The lesson was edited twice during the review (packet 9a3ccfd8b15856f4, now 9dfa7aad49ed4b22); the diffs were judged and the simulation rerun on this version.
- Fourth misconception, new wording: correct condition for buoyant force = weight.
- All numbers recomputed with own formulas: example, siirto 282 kg, check-2 320 cm³, check-3, person in air, iceberg; mistake values agree.
- Simulation readings, 45 combinations, held at 15 cm and released from 0 and 30 cm: all forces and settled fractions match own model; only the arrows fail.
- Experiment 3 depths give 0, 4.91, 9.81, 9.81 N; each setup isolates its varied parameter (setups read only).
- Pressure figure, "kaava", "ydin": force arrows and submerged parts to scale.
- Static force diagrams: right; each wrong option has one error.
- Theory conditions (floating, depth, release, added mass): stated, inside FY4 scope.
- Predictions, revision, conclusion, exit ticket: one correct option each, feedback physics right.
