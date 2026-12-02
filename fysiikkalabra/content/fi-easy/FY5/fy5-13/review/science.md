VERDICT: PASS
CONTENT-HASH: 88f5953f2459f695

## Blocking

## Polish
- assets/sims/fy5/fy5-13/sim.js:984–992 — away from resonance the picture still labels S and K, e.g. K at the vibrator and S at the pulley at the 50 Hz load state. This is physically right for the driven steady state, but a student may read it as a standing wave at any frequency — optional: one sentence in `model` saying that away from the eigenfrequencies the amplitude stays at about the drive's own amplitude, so the S/K pattern is weak.
- lesson.md:320 (Esimerkki, Periaate) — "kireys ... pysyy samana" when the string is pressed is an idealisation (pressing stretches the string slightly). The task text states it, so this is level C; it could say "oletetaan".

## Checked
- One script recomputed everything with my own formulas, outside lesson-answers.py: worked example v = 2Lf₁ = 143 m/s, L′ = 0,433 m; Etsi virhe 200 → 100 Hz, λ₁ = 3,4 m, distractor 400 Hz; siirto 3v/(4L) = 170 Hz, mistakes 113, 227, 56,7; tarkistus-2 λ₃ = 4L/3 = 0,80 m, mistakes 0,40 and 2,4; pysähdy 0,60 m and 300 Hz; misconception 2,40 m. All match lesson-answers.py.
- Reimplemented the sim's steady state (numpy): string 0,60 m / 120 m/s gives A ≈ 16,7 mm at 100, 200 and 300 Hz with 2/3/4 nodes and 1/2/3 antinodes, and 1,0 mm at 50, 150 and 250 Hz. The closed pipe 0,85 m peaks at 100, 300 and 500 Hz, with 1,0 mm at 200 and 400 Hz and 1,41 mm at 150 Hz. The open pipe peaks at 200 and 400 Hz. Every number in the prediction feedback and the conclusion's model answer agrees.
- sim.js implements the stated model (k = 2πf/v − iα, α = 0,06/L; eigenfrequencies not inserted). Peak 1/sinh(0,06) = 16,7 for every mode. simState gives A, solmut, kuvut and lambda. Experiments lock tila, L (and v for the string); v is disabled for the pipes. The initial values are reachable on the slider steps.
- superpositio figure: λ/2 = 107 px node spacing, the reflection inverted at the wall, a sum amplitude of 2a, and the T/8 and T/4 frames (cos ωt envelope) are correct.
- solmut, kieli and putket figures: λ/2 and λ/4 brackets, L = nλ/2, open pipe f₁/f₂ and closed pipe f₁/f₃ conditions are correct.
- Theory: node/antinode mechanism, energy transport (with the no-loss assumption stated), resonance, displacement nodes in pipes, end correction and v = 340 m/s stated, closed pipe odd harmonics, octave.
- Every choice item has exactly one correct option; the distractors' feedback is right (kertaus, ennuste-1/2, virhe, tarkistus-1).
- The exit ticket, the summary, the glossary terms and the tarkistus-3 model answer agree with the theory.
- Scope: standing waves are a FY5 central content; no later-course physics.
