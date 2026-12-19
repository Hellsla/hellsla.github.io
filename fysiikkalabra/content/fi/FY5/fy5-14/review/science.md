VERDICT: PASS
CONTENT-HASH: 01c53ad511310d23

## Blocking

## Polish
- inquiry.json:231 — the spectrum item asks for the "soitetun sävelen" fundamental, but the text says the student sang a vowel. — Write "lauletun sävelen".
- inquiry.json:258 (fft, step 2) — "vähintään kaksi kertaa" states Nyquist as ≥. Strictly it is more than twice (C). — Optionally "yli kaksi kertaa".
- glossary.json (huojunta, Doppler-ilmiö) — the glossary has f_h, v_s, v_h where the lesson has f_H, v_L, v_H. — Align the symbols (shared file).

## Checked
- One script recomputed every number beside lesson-answers.py, and all agree. Example: 30,0 m/s, 341,10 / 285,78 / 55,3 Hz, rise 30 vs fall 25 Hz. Error-spotting: 586/659 Hz. Transfer: 2076,8 Hz, mistakes 1929/2012 Hz. Check 2: 342,9 m/s, mistakes 0,343/686. Beats: 4,0 Hz. Exit ticket: 3 / 438,5 Hz. Retrieval: 0,486 m.
- sim.js ported to Python: the arrival-time solution for A and B, the front spacing and the glow timing are right. At u = 0/34/102 m/s it gives 444,4/571,4 Hz (source moving) and 440/520 Hz (listener moving), λ_A 0,765/0,595 m. These match every feedback and model answer.
- Experiments: tila and f0 locked, only u varied (step 2, 34 and 102 reachable). simState holds fA, fB, lamA. u ≤ 150 < v. Model box: still air, one line, constant speed, model values.
- Doppler: derived from front spacing (source) and meeting rate (listener). Conditions stated: no wind, motion along the line, one mover, v_L < v. Constant pitch at constant speed and the gradual drop at the roadside are said the same way in the misconception text, ennuste-1, the example and the reflection.
- Every choice item has exactly one correct option, and each distractor's feedback is right.
- Figures: pressure peaks sit at the compressions; the log-band edges are at 20 Hz and 20 kHz; spectrum peaks at 200–1000 Hz with the largest at 400 Hz; 4 beats per second; Doppler λ_B/λ_A ≈ 1,4/0,6.
- Timbre, harmonic series, octave and FFT resolution (10 Hz) are right; the fundamental is the peak spacing, not always the tallest peak.
- The speed-of-sound table and its reasoning, frequency unchanged at a boundary, and the infrasound and ultrasound examples are right.
- Scope is within FY5 sound; the Doppler formulas are marked Lisätiedoksi.
