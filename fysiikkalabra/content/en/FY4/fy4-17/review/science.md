VERDICT: PASS
CONTENT-HASH: 603c71503208ccf5

## Blocking

## Polish
- lang/en.json:2839 (`selite`, in the simulation's closed box) — "the forces are drawn to the same scale" has no exception, but sim.js now shortens long arrows (steel, mercury) and marks them with a break — add "except an arrow with a break mark", in every language; update the header comment of sim.js (lines 1–23) too.
- assets/sims/fy4/fy4-17/sim.js:219–229 — steel at rest on the bottom at 1280 px: the label G lies on the shaft of N — move the label or N.
- lesson.md:5 (hero) — by area about 22 % of the drawn iceberg is above the water, while the exit ticket says about 10 % — make the tip smaller.
- lesson.md:101, figure "ydin" — acceleration arrows 40 (aluminium) and 36 (wood), but the values are 0.63g and 0.67g — make the wood arrow the longer.
- exit-ticket.json:9 — "the weight of the balloon": say "the balloon and the gas in it", as the theory does.

## Checked
- The lesson was edited during the review (b3e35dd6cf6b7de8 to 603c71503208ccf5: arrow scale and break marks in sim.js, the sim's lead text). The diff was judged, the page rebuilt and my simulation runs repeated on the new version.
- All numbers recomputed with own formulas: example 0.640 and 6.40 cm, siirto 282 kg, check-2 320 cm³, check-3 2.65, 0.981 and 1.67 N, person in air 0.89 N and 687 N, iceberg 0.90; mistake values agree.
- Simulation, 45 combinations of substance, liquid and volume, held (15 cm) and released (0 cm): buoyant force, rod force, normal force and settled fraction match own model.
- Experiments 1–4 run through Set up and Record: the tables give every number quoted in the feedback and model answers; only the intended parameter varies.
- Moving cube: resistance opposes the velocity, and the net force agrees with the acceleration.
- Break marks: equal forces stay equally long, the order of sizes is kept, unshortened arrows stay to scale, and the lead text explains the mark.
- Pressure figure: arrows proportional to depth.
- Force diagrams (theory, example, check-1 options, check-3 model): forces, directions, points of application and lengths right; each wrong option has one error, matching its feedback.
- Archimedes' principle, floating condition, depth independence, release equation and added-mass caveat: conditions stated, inside FY4 scope.
- Predictions, revision, conclusion and exit ticket: one correct option each, feedback physics right.
