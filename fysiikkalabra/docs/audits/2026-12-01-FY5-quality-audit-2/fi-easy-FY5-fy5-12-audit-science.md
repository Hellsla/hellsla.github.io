VERDICT: PASS
CONTENT-HASH: 35eba6679b24fc5b

## Blocking

## Polish
- inquiry.json:53 — the pending text names the stage "Teoriatiivistelmä"; the stage is now *Teoria* — say "osion Superpositioperiaate Teoriassa" (Minor, consistency).
- lesson.md:158 — "Niiden summa on lähes kanttiaalto": three odd harmonics give a recognisable but still clearly rippled square wave (the figure caption says "jo lähes kanttiaallon muotoinen", which is fairer) — e.g. "muistuttaa jo kanttiaaltoa" (Minor, C-level).

## Checked
- Superposition with signs, pulse example 3,0 − 2,0 = 1,0 cm, unequal amplitudes 3 − 2 = 1 mm, the two conditions for complete cancellation; energy redistribution (not lost) stated correctly.
- Conditions Δs = nλ and (n + ½)λ stated with their premise (in phase, same frequency) in theory, summary, glossary, exit ticket; triangle-inequality bound |Δs| ≤ d and finite number of lines correct; frequency-detuning remark correct.
- One script recomputed everything from the task data with my own formula A_P = 2|cos(πΔs/λ)|: koe-1 (x = 0, 1,4, 3,0, 4,9, 7,4 → Δs 0, 0,97, 2,00, 3,02, 3,99 cm; A_P 2,0, 0,09, 2,0, 0,06, 2,0 mm), koe-2 (λ = 1, 2, 4 → ratio 2, 1, 0,5; A_P 2, 2, 0; f 20, 10, 5 Hz), kertaus 0,68 m, worked example 0,500 m / 1,25 m / 2,5, siirto 1000 Hz (mistakes 2000, 32,9), tarkistus-2 4,0 mm, virhe ratio 1 — all agree with lesson-answers.py and the texts.
- Experiments: koe-1 locks d, λ and varies x; koe-2 locks d, x (s1 = 10,0, s2 = 8,0 cm, 3-4-5 triangle) and varies λ — each isolates its parameter; slider steps reach every requested value; simState provides ds, ratio, AP, f.
- sim.js: two in-phase sources, y_i = A sin(2π(ft − s_i/λ)), A_P from the summed signal (emerges, not formula); nodal hyperbolas a = (n+½)λ/2, b² = c² − a² correct; no decay and no reflections stated in *Mallin oletukset*; values called model values.
- Figures: *kuvio* (d = 2λ) to scale as claimed — antinodal lines at 30°, nodal at 14,5° and 48,6° from the normal measured on the picture; *ehdot* amplitudes 26 + 26 = 52 px and exact cancellation; *pulssit* doubled height and pass-through; Fourier bars and curves 1 : 1/3 : 1/5.
- Predictions: exactly one correct option each; every distractor's feedback names the right physics and correct numbers (model values 0,97 cm, 0,1 mm).
- tarkistus-1, virhe, Fourier spectrum question: one correct option each, distractor feedback correct (spectrum axis frequency not time; perustaajuus 110 Hz).
- Explain model answers (johtopäätös, tarkistus-3): tihentymä/harventuma for sound, peittäminen removes the cancelling wave, higher f → smaller λ → denser quiet spots; criteria ask only what the tasks give.
- Scope: superposition and two-source interference in FY5 central contents; Fourier marked optional per slot.

## Scores
- Dimension 1 (physics correctness): 5 — every number, condition and model statement checks; the simulation's limits are stated.
- Dimension 6 (consistency, physics): 5 — theory, summary, glossary terms, predictions, feedback, sim and exit ticket say the same; only a stage-name slip in one pending text.
- Findings: both Minor (no A/B items).
