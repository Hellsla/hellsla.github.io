VERDICT: PASS
CONTENT-HASH: 498c8be01316ead9

## Blocking

## Polish
- lesson.md:40 — "The water is at rest along whole lines" sits next to "almost at rest" in the next sentence, the pysähdy and tarkistus-1. In a real ripple tank the amplitudes differ a little (later the text explains this with 3 mm and 2 mm) — write "almost at rest" here too, so every place says the same.
- lesson.md (Fourier analysis) — "Every periodic signal … can be written as a sum of sine waves" leaves out the constant (mean) term and the phases. That is a fair simplification at this level (C), so change nothing unless the wording is edited anyway.
- lesson.md, figure `kuvio` — (carried) the label "nodal line" has no leader line and sits between two dashed lines — add a short leader.

## Checked
- Recomputed everything in one script with my own formulas (A_P = 2A|cos(πΔs/λ)|, the geometry from the calc box). Koe-1 at x = 0, 1.4, 3.0, 4.9, 7.4 cm gives Δs = 0, 0.972, 2.00, 3.021, 3.991 cm and A_P = 2.0, 0.09, 2.0, 0.06, 2.0 mm. Koe-2 at λ = 1, 2, 4 cm gives ratio 2, 1, 0.5, A_P = 2, 2, 0 mm and f = 20, 10, 5 Hz. These agree with lesson-answers.py, the feedback of ennuste-2, the koe-2 question and the johtopaatos model answer.
- Worked example: λ = 0.500 m, Δs = 1.25 m, ratio 2.5, so destructive. It is solved symbolically first, the significant-figure argument and the reasonableness check hold, and the check names the reflections and the weaker far source.
- siirto: f = v/(2Δs) = 1000 Hz. The mistake values 2000 Hz and 32.9 Hz are right, and so is the two-figure rounding from Δs = 0.17 m. tarkistus-2: 4.0 mm. kertaus: 0.68 m. virhe: Δs/λ = 1, so constructive.
- Each choice item has exactly one correct option. Every distractor is really wrong and its feedback names the right mechanism (pulses pass through each other, phase is set by Δs/λ, the pattern stays in place).
- Experiments: koe-1 locks d and λ and varies x. Koe-2 locks d and x, and x = 3 cm is a 3-4-5 triangle, so Δs = 2.0 cm stays constant while λ varies. simState exposes ds, ratio, AP and f.
- sim.js (changed): the waves y_i = A sin(2π(ft − s_i/λ)) and the sampled amplitude match the calc box. The nodal-line hyperbolas use a = (n+½)λ/2 and c = d/2, and the loop limit (n+½)λ < d is right. The model box states the assumptions (no decay with distance, no reflections, no damping, the motion slowed down). The English UI and readout render correctly at 1280 and 390 px.
- The kuvio figure is to scale as it claims: with d = 2λ its lines lie at 0°, 14.5°, 30° and 48.6°, which match sinθ = Δs/d.
- The pulssit figure shows the right directions after the meeting and the dashed component pulses. The matkaero construction is correct. The ehdot figure shows twice the amplitude for the in-phase case and a zero sum for the opposite-phase case.
- Fourier figure: the amplitudes are 1 : 0.34 : 0.20, the bars 1 : 0.33 : 0.20, the periods are in the ratio 1 : 1/3 : 1/5, and the sampled sum matches the parts.
- Theory, summary, exit ticket and glossary terms agree. The conditions are stated for in-phase sources of the same frequency, Δs ≤ d follows from the triangle inequality, and the energy is redistributed, not destroyed. Everything stays within FY5 scope. Hash 498c8be01316ead9 at the start and at the end.
