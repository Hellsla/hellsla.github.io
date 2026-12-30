VERDICT: PASS
CONTENT-HASH: 498e96b36acac536

## Blocking
None.

## Polish
- lesson.md:468 — only the source's speed is limited, but a listener moving away must also be slower than sound — "the speeds are less than the speed of sound" (same in Finnish).
- lesson.md:542 — 55.32 Hz comes from the rounded intermediates; unrounded it is 55.31 Hz; the answer 55 Hz is unaffected.
- inquiry.json:404 — "about 3.7 %, that is, about 75 Hz": 3.7 % of 2000 Hz is 74 Hz and the actual rise 76.8 Hz — "about 74 Hz, slightly more with the exact formula".
- inquiry.json:107 — "the speed of the source": in the other situation the same slider sets the listeners' speed — "the speed of the source or the listeners".

## Checked
- English against Finnish, text by text: same claims, conditions, numbers and formulas; the added note on the subscripts H and L is right.
- Doppler values recomputed by solving arrival times numerically: 444 and 571 Hz for the moving source, 440 and 520 Hz for the moving listener; λ_A 0.765 and 0.595 m.
- Simulation run on the English page gives the same values; its code uses no Doppler formula.
- Recomputed: train 341.1, 285.8 and 55.3 Hz, violin 437 Hz, moped 586 and 659 Hz, buzzer 2077 Hz (mistakes 1929 and 2012 Hz), microphones 343 m/s, siren 0.49 m.
- Spectrum task figure with its new axis "strength": peaks at 200–1000 Hz, strongest at 400 Hz; matches the question and feedback.
- Beat task figure: tallest at 0, 0.25, 0.50, 0.75 and 1.00 s, so 4.0 Hz.
- Theory figures viewed: pressure maxima at the compressions, hearing range, same period T, beat period, wavefront spacing in both Doppler cases.
- Experiments: situation and f₀ locked, only the speed varies; measured keys exist in simState.
- Choices: exactly one correct option each; feedback names the right mechanism.
- Peak spacing f₁ (string, open pipe) and 2f₁ (closed pipe) stated with its condition; Doppler formulas marked as further information.
