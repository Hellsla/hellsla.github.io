VERDICT: PASS
CONTENT-HASH: 8885f1c6db4750a6
SCOPE: delta added-exercise from 92e799ac9ec2be47 base 267855b7335a

## Blocking

## Polish
- exercises.json fy7-9-L1-10, the correct choice's feedback: "λ_max = b : T, so λ_max = b : T = …" repeats the formula. Drop the first clause.
- Same task, the 10⁻⁸ m choice's feedback: 9.3 nm sits at the boundary between extreme UV and soft X-rays. "Extreme ultraviolet or X-rays" would be exact.

## Checked
- Added fy7-9-L1-10, recomputed with my own formula: λ_max = b/T = 2.898e-3 / 310 = 9.35e-6 m. The mantissa 9.35 is above 3, so the order of magnitude is 10^-5 m (infrared). Exactly one choice is correct.
- Distractors recomputed: the Celsius value gives b/37 = 7.83e-5 m (10^-4); multiplying gives b·310 = 0.898 m (10^0); µm read as nm gives 9.3e-9 m (10^-8). 310/37 = 8.4 ("more than eight times") is right. Each feedback names the real mistake.
- The model condition is stated: skin radiates approximately like a black body in the infrared (true, emissivity about 0.98), so Wien's law applies. b is MAFY's value and is given in the task.
- The solution is complete: given values, principle, symbols first, mental estimate, closer calculation, rounding rule, and a real check (303–313 K gives 9.26–9.56 µm, the same decade; consistent with thermal cameras).
- answers.py: `ref`, `lo`, `hi` and the asserts implement the same physics and reproduce my values.
- Consistent with L1-03 (307 K gives 9.44 µm).
- The hash changed during the review (c3c339d993a50fe0 → 8885f1c6db4750a6). The only change is in lessons/FY7/fy7-9/figures.py `_opt_peak` (a lesson option figure that no exercise shows), so no exercise, solution, answer or task figure changed. Hash stable at 8885f1c6db4750a6 at the end.
