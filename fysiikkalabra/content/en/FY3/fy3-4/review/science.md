VERDICT: PASS
CONTENT-HASH: e944c92f2b7c98b2

## Blocking

## Polish
- lessons/FY3/fy3-4/sim.js:935 (`water`) — The new vertical shading, tone 1.3 to 0.74, spans about 70 colour levels. The density encoding over 700–1300 kg/m³ spans only about 30. Read as "darker = denser", the colour could suggest the liquid gets denser with depth, against the model box ("equally dense everywhere"). This is acceptable: it is the usual picture of light absorbed in water, the hero and scene figures show the same, and the sim never labels the colour as density. Fix: soften the gradient (for example 1.15 → 0.88).
- lesson.md (water-column figure, teacher-approved) — The label "bottom pressure $p = G/A = \rho g h$" leaves out $p_0$. Fix: label it "pressure caused by the water". This needs the teacher's approval (carried over).
- inquiry.json exp-1 solution — The two significant figures are justified by "the depth difference is known to two figures", but the slider settings are exact. Fix: the readout precision is what limits the answer; say so (carried over).

## Checked
- `git diff origin/main` of sim.js: only drawing changed. The formula p = p₀ + ρgh, slope, simState, simDebug, the adapter, controls, labels and label placement are untouched.
- Arrows: same length (8 + 20·p/360) and same places; only a white underlay was added. At h = 20 m the downward arrow is still dropped because the gauge rests on the floor.
- The glow under the line and the halo on the point share the line's and the point's geometry, so values are still read at the centre. The slab, rim and card imply no physical quantity.
- Captures: 20 m / 1240 shows 344 kPa (my 344.3). 3 m / 720 with gauge pressure only shows 21 kPa (21.2), with the line from the origin to 141 at 20 m. 0 m / 1000 shows 101 kPa, on the p₀ line.
- One script recomputed: pysahdy 300 kPa; dam at 30 m 294 kPa ("about 290"); worked example 117 720 Pa, 218 720 Pa, 1765.8 N; recap 29 430 N and its distractor 306 N.
- pred-1: 150 → 199 kPa. pred-2: 98 → 122 kPa (+24 %) and total +11.8 %. Exactly one correct option in each, and the distractor feedback is right.
- exp-1: 9.81 kPa/m, and the mistakes 9810 and 19.9 match their errors. Each experiment locks the other parameter, and pOver and pTotal are in simState.
- Find the error: 29 kPa. Barometer: 0.757 m, mistakes 10.3 and 7.57·10⁻⁴. check-2: 892 → 890 kg/m³, mistakes 2180 and 0.892. Eardrum: 29 kPa, 1.8 N.
- Exit ticket: 49 kPa and 150 kPa. The theory, summary, checks and sim boxes agree. Everything is inside FY3; buoyancy is only named as "a different thing".
- The hash (`--lang en`) was e944c92f2b7c98b2 at the start and at the end.
