VERDICT: PASS
CONTENT-HASH: 6457409c25c9c1bf

## Blocking
None.

## Polish
- inquiry.json:290 — exp-3 model answer: "Siis mittaukset antavat saman tiheyden" — the slider value lies inside the uncertainty interval, which shows agreement, not equality (guardrails, "Showing uncertainty") — "Siis mittaukset sopivat liukusäätimen tiheyteen". Not blocking: the preceding clause states the comparison correctly and the text is teacher-approved.
- lesson.md:188 — pressure "only" on depth, density and surface pressure leaves out g, which the theory and the summary name — add g. True with g fixed, so not blocking.

## Checked
- Theory: p = F/A (perpendicular force, mean pressure), p = p₀ + ρgh with constant ρ and g, isotropy at rest, dam loaded by gauge pressure; the changed air pressure sentence is right.
- Worked example: 117 720 Pa, 218 720 Pa, 1765,8 N, 180 kg; dam at 30 m 294 kPa.
- pred-1 to pred-3: 150,05 → 199,1 kPa (1,33×), 98,1 → 121,6 kPa (+24 %), total +12 %; one correct option each; the new pred-3 feedback is right and points to the derivation.
- exp-1 to exp-3: only the named parameter varies; simState gives pOver and pTotal at those values.
- exp-3 recomputed from the five exported pressures: slope 12,165 kPa/m, intercept 101,34 kPa, ρ = 1240 kg/m³.
- exp-3 extreme lines by an independent scan of all slopes: 12,275 kPa/m (1251 kg/m³, 100,6 kPa) and 12,042 kPa/m (1227 kg/m³, 102,5 kPa), half-range 12 kg/m³; contact depths 4 and 8 m, 8 and 20 m are right.
- exp-3 noise: σ = 1 kPa clipped at 2σ, so ±2 kPa is a fair stated uncertainty; the data are called simulated.
- Numeric tasks: 9,80 kPa/m; mercury 0,757 m (water 10,3 m); density 891,9 → 890 kg/m³; mistake values; eardrum 1,8 N.
- sim.js implements the model; limits are said; the graph figure is to scale.
- Read against the Finnish text: same physics, numbers, options and criteria. Hash the same at start and end.
