VERDICT: PASS
CONTENT-HASH: be09786ce44c0daa

## Blocking
None.

## Polish
- lesson.md:468 — only the source's speed is limited, but the formula for a listener moving away also needs v_H < v — “nopeudet ovat pienempiä kuin äänen nopeus”.
- inquiry.json:296 — the reasonableness check speaks of narrowing points, while the task speaks of the area's height — “neljä matalaa kohtaa”.

## Checked
- Both findings of the previous round are corrected: lesson.md:384 gives the peak spacing f₁ for a string and an open pipe and 2f₁ for a pipe closed at one end; the third misconception no longer mentions the spacing.
- Own script, arrival times by numerical root search: moving source 444.4 and 571.4 Hz (B 363.6 and 307.7), λ 0.765 and 0.595 m; moving listeners 440 and 520 Hz (B 360 and 280), λ 0.85 m.
- Train 341.10, 285.78 and 55.3 Hz; violin 437 Hz; moped 586 and 659 Hz; buzzer 2077 Hz, mistakes 1929 and 2012 Hz; microphones 343 m/s; siren 0.49 m; all agree with lesson-answers.py.
- sim.js (read, not run): arrival equations and spacing are right in both cases, no Doppler formula is used; each experiment locks the case and f₀ and varies only the speed.
- Doppler picture (measured from the capture): spacing in front to behind about 0.42, expected 0.6/1.4 = 0.43 at 0.4 v; the lower fronts are concentric and even.
- Spectrum and beat task graphs match their answers: peaks 200–1000 Hz with 400 Hz strongest; tallest at 0, 0.25, 0.50, 0.75 and 1.00 s.
- Pressure maxima lie at the compressions; the two waves of the beat figure differ by two vibrations over two beat periods.
- Exactly one correct option in each choice; feedback, hints, model answers and exit ticket agree with the theory.
- Sound speeds, 17 m–1.7 cm, hearing range, FFT resolution 10 Hz and the sampling condition are right.
- Hash unchanged at the end.
