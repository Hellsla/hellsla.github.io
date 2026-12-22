VERDICT: PASS
CONTENT-HASH: 6cb35050ad218c45

## Blocking

## Polish
- inquiry.json `aineisto` correct-option feedback — the speed is read from two raw points (1.0 s and 5.0 s, 0.475 m/s), while the task asks the student to fit a line and read it from the line (guardrail "Fits": read the slope from the fitted line). The least-squares line gives 0.49 m/s and 0.44 m, so "about 0.5 m/s" still holds — say "from two points on the fitted line, e.g. at 1.0 s and 5.0 s".
- lesson.md Worked example / inquiry.json hook — s0 = 119.0 AU (Burlaga et al. 2019) differs from the 119.7 AU in the course scope note and possibly in fy1-2's model. 119.0 AU is the published crossing distance, so it is not an error here, but the difference between chapters should be explained or made the same (guardrail "Numbers agree between chapters").
- inquiry.json `siirto` solution — "two significant figures as in the time 45 s": 120 m is the weaker datum. The answer 390 m is fine, but the reason given is shaky.

## Checked
- Recomputed in one script: 2922 days, 1 325 462 km/day, 0.0088602 AU/day, 144.89 AU ≈ 2.17·10^10 km, 142.56 AU for 15 Feb 2026, and the reasonableness check (3.16 AU/yr).
- The claim about the Sun's gravity: the energy method gives Δv ≈ −87 m/s over 119→145 AU, which matches "about 0.1 km/s".
- The comparison between distance from Earth and distance from the Sun (±~1 AU over the year) is stated correctly, and the 0.5 AU difference is not over-interpreted.
- Stop-and-think items (18 m; slope −2.0 m/s, |v| = 2.0 m/s; parallel lines), unit examples (72 km/h → 20 m/s, 90 km/h → 25 m/s), the misconception (10 m, 14 m) and the exit ticket (30 km; 10 m): all correct.
- The (t, s) graph figure measured from its pixels: both lines have v = 3 m/s, s0 = 5 m, the triangle is Δt = 2 s and Δs = 6 m. It is to scale as its label says. The motion diagram has equal gaps.
- Predictions 1–2, the Find-the-error item and checks 1–3: in each, exactly one option is correct, and every distractor's feedback is correct (14 m, 23 m against 33 m, horizontal line = at rest).
- Numeric tasks: siirto 390 m (mistakes 1092, 270) and tarkistus-2 s0 = 4.0 m (mistakes 7, 3) check out.
- Experiments koe-1 and koe-2: s0 and v are locked and only t varies. Values at 2/4/8 s stay inside the track (≤ 22 m of 60 m). simState gives `s` and `ds` = v·t. The quotients in the feedback and the model answer (5.0, 3.5, 2.0 m/s) are correct.
- sim.js implements s = s0 + vt. The slope readout is (pos(6) − pos(2))/4 s = v. The model box states its limits (no acceleration, positive direction only). It shows no s/t ratio, so the pattern is the student's own to find.
- Scope: s = s0 + vt and a linear model only. Negative slope and |v| are handled as a fair FY1 simplification (C).
