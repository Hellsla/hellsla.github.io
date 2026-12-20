VERDICT: PASS
CONTENT-HASH: c77377a818548828

## Blocking

## Polish
- lesson.md:209 (pysahdy after the graph): the graph's tick labels are every 600 µN, so 417 µN and 104 µN are not readable off it; "The graph shows the same value" is strong. Fix: "about 100 µN, as the graph shows" (carried).
- inquiry.json:672 (siirto, mistake 6378): the feedback reasons with "g ∝ 1/r²" although the task asks about the force; "F ∝ 1/r²" fits the core path better (carried).
- sim.js picture(): two faint dust clouds and cross-shaped star glints are drawn behind the boulders. It reads as far-off scenery (C); keep glints away from arrow tips if tuned again.

## Checked
- Hash the same at the start and at the end (c77377a818548828). The diff against the last reviewed sim.js (0440f38) changes only graphics: background gradient and dust glows, star glints, rock shading and craters, a dark outline round the arrows, the graph paper. model(), radius(), unit(), arrow lengths, record(), simState and the adapter are untouched.
- Sim physics: F = γm₁m₂/r², F₁ = F₂, a₁ = F/m₁, a₂ = F/m₂, radius from ρ = 3000 kg/m³ at 40 px/m (10 t: R = 0.93 m, so the spheres do not overlap at r = 2.0 m). Screenshots at 390 and 1280 px: arrows 83.4 px for 83.4 µN at 50 µN per bar, a₂ about 104 px for 41.7 nm/s² at 20 nm/s² per bar, matching the readout.
- One script recomputed every lesson number with my own formulas, and lesson-answers.py gives the same: 0.28 µN, 686 N, 1.96 N, 3.3·10⁻²⁵ m/s², table g 1.62/3.71/9.80/24.8/274 m/s², graph points 1670/417/185/104/66.7 µN, worked example 1.99·10²⁰ N and 8.93 / 4430 m/s² at 300 km.
- inquiry.json: predictions 83.4 µN, 41.7 and 8.34 nm/s², 742→185 µN, Fr² = 6674 µN·m², 82.4 µN at 9 m; numeric 4.0 (mistakes 2, 0.25); Moon test 2.72 mm/s² against 2.70 predicted; transfer 2640 km (mistakes 6378, 9020); check 2 9.0 N (18, 144); astronaut 130 N; exit 6.7·10⁻¹¹ N.
- Exactly one correct option per choice item; distractor feedback right.
- Experiments: koe-1 locks m₁ and r and varies m₂; koe-2 locks both masses and varies r (slider step 0.5 m reaches 3, 6 and 9 m); simState has F1, F2, a1, a2.
- Conditions stated: spherical symmetry and r between the centres, the snapshot (no motion), model values; field strength marked as extension, within FY5 scope.
