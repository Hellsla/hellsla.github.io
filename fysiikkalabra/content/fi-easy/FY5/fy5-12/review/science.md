VERDICT: PASS
CONTENT-HASH: 330028742104c0ba

## Blocking

## Polish
- lesson-answers.py — the packet shows it, but the file is not in `content/fi-easy/FY5/fy5-12/` (nor `content/fi/…`), so it could not be run — check that it is committed where the pipeline expects it. Its numbers agree with my own recomputation.
- lesson.md:221 — "kolmion yksi sivu on lyhyempi kuin kahden muun sivun summa" is the right inequality but reads indirectly for |s1 − s2| ≤ d. Could say "kahden sivun erotus on enintään kolmas sivu" (style only).

## Checked
- Recomputed everything in one script with my own model, A_P = 2A|cos(πΔs/λ)|. Koe 1 (d = 6, λ = 2): Δs = 0 / 0,97 / 2,00 / 3,02 / 3,99 cm, A_P = 2,0 / 0,09 / 2,0 / 0,07 / 2,0 mm. Koe 2 (x = 3, 3-4-5 triangle): Δs/λ = 2, 1, 0,5, A_P = 2, 2, 0, f = 20, 10, 5 Hz. All match ennuste-2's feedback, koe-2's question feedback and the johtopäätös model answer.
- Kertaus: 0,68 m. The distractors 1,47 → 1,5 m and 170 000 (unit m/s²) are right. Worked example: λ = 0,500 m, Δs = 1,25 m, ratio 2,5, destructive. Siirto: 0,17 m → λ = 0,34 m → 1000 Hz, and the mistakes 2000 Hz and 32,9 Hz are right. Tarkistus-2: 4,0 mm.
- sim.js: the wave form, the source positions, s1/s2, A_P taken from 360 samples of the sum, and the colour map (same phase convention, light = crest) all implement the stated model. The nodal hyperbolas are 2a = (n+½)λ with foci ±d/2, looping while (n+½)λ < d. The simState keys ds, ratio, AP and f exist. The slider steps reach every value the experiments ask for.
- The experiments isolate the varied parameter. Koe 1 locks d and λ. Koe 2 locks d and x, so Δs stays 2,0 cm, and it says that f changes along with λ.
- The model box states point sources, the same phase and frequency, no amplitude decay with distance, no reflections or damping, and that the numbers are model values.
- The kuvio figure (d = 2λ, claimed to scale): the n = 1 line's asymptote is at about 30° (sin θ = 0,5) and the nodal lines are placed correctly. The ehdot figure: in phase vs. antiphase, sum 2A vs. 0. The Fourier figure: amplitudes 1 : 0,33 : 0,20 and frequencies 1:3:5 in both the curves and the bars, on a linear axis. The pulssit figure: sum and cancellation are right, and the pulses keep moving afterwards.
- Ripple-model image: the source spacing is about 3λ, as the caption says.
- Conditions are stated where they are used: same phase and frequency, equal amplitudes for full cancellation, the finite number of lines (Δs ≤ d), energy redistributed rather than lost, and the pattern drifting if the frequencies differ.
- Assessment: exactly one correct option in every choice item, and each distractor's feedback names the actual error (ennuste-1/2, koe-2, fourier, virhe, tarkistus-1).
- The exit ticket, the summary and the glossary agree with the theory (Δs = |s1 − s2|, nλ and (n+½)λ, the centre line strong at every frequency).
- Scope: superposition and two-source interference fit FY5's central contents. Fourier is optional, as the slot says.
