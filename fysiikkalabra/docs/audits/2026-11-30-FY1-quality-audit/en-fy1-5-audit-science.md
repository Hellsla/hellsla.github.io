VERDICT: PASS
CONTENT-HASH: 149d9f8c6d577024

Quality audit (science, full), not a gate. Focus: does the English translation keep the physics of the Finnish source (numbers, units, conditions)? Hash checked at start and end, unchanged.

## Findings
1. **Minor (presentation, en only): the simulation's readout shows Finnish decimal commas, and the commas sit next to an English decimal point.** Evidence: `assets/sims/fy1/fy1-5/sim.js:165` `tx = (x, d) => x.toFixed(d).replace('.', '{,}')` is used for every value. `lang/en.json:687` hard-codes `4.0\,\text{s}`, so the English readout reads e.g. "8,0 m / 4.0 s = 2,0 m/s", while the lesson text and the experiments use "2.0 m/s". The physics is right, but the notation differs within one line. Fix: format the decimal separator from the page language, for example a `__('dec')` string or a shared helper in `sim-embed.js`.
2. **Minor (source-level, the same in fi, en and fi-easy): the Voyager 2 data don't match the course scope note.** Evidence: lesson.md, worked example: "$s_0 = 119.0\,\text{AU}$ … (Burlaga et al. 2019)" and "$v = 15.341\,\text{km/s}$ … at the crossing (NASA/JPL)". The scope note gives "119,7 AU (NASA/JPL)" and calls 15,341 km/s the current JPL mission-status speed. The lesson's own Principle step says gravity slowed the probe by about 0.1 km/s over 2018–2026, which suggests 15.341 km/s is not the speed at the crossing. The lesson is consistent with itself: the model value 142.6 AU vs JPL 143.05 AU is right with 119.0 AU. Fix: have the teacher pick one source pair. Either relabel the speed "(NASA/JPL, mission status)" without "at the crossing", or update the scope note.

No Critical or Major findings.

## Translation fidelity (evidence)
- A script counted every number in lesson.md, inquiry.json, exit-ticket.json, exercises.json and solutions.md in fi and en. The counts match exactly (no number missing or added).
- All three inline SVGs have the same geometry in fi and en. The graph is checked to scale: 3 m/s; s₀ = 5 m; the triangle is 2 s / 6 m.
- In inquiry.json the correct-option pattern, `answer`/`tolerance`/`mistakes`, experiment `initial`/`locked`/`vary`/`measure` and hint and criteria counts are the same as in fi.
- The conditions are carried over: "starts from the zero point", "Only the distance … not the position, when $s_0 \neq 0$", "object moves in the positive direction", the sim's model box (no friction, no acceleration), and "model value" in the worked example and in tarkistus-3.

## Recomputed (one script, own formulas)
Worked example: 2922 days, v = 0.0088602 AU/day, s = 144.89 AU ≈ 2.17·10¹⁰ km. The 15 Feb 2026 value of 142.56 AU checks. Siirto 390 m (mistakes 1092 and 270 are the real errors). tarkistus-2 4.0 m (mistakes 7 and 3). ennuste-2 14 m. virhe 23 m. Exit ticket 30 km and 10 m. Experiment quotients 5.0 and 3.5 m/s. All match.

## Scores
- **1 Physics and mathematical correctness: 4.** Every claim and number is right and the same as the Finnish source. Only a small source-labelling imprecision (finding 2) leaves a less-than-perfect score.
- **6 Experimental reasoning and data analysis (physics): 4.** The experiments isolate t with s₀ and v locked, and simState gives `s` and `ds`. Model values are labelled throughout. The JPL comparison judges how far the comparison can test the model. Uncertainty itself is touched only in the Voyager comparison.
