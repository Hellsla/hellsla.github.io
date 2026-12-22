VERDICT: PASS
CONTENT-HASH: 8527ec9d491968b6
SCOPE: delta added-exercise from 92e799ac9ec2be47 base 267855b7335a

## Blocking

## Polish
- exercises.json fy7-9-L1-10 (correct option's feedback): "$\lambda_\text{max} = b : T$, so $\lambda_\text{max} = b : T = 9.3 \cdot 10^{-6}\,\text{m}$" states the formula twice. — Write "$\lambda_\text{max} = b : T = 2.898 \cdot 10^{-3}\,\text{m·K} : 310\,\text{K} = 9.3 \cdot 10^{-6}\,\text{m}$".
- exercises.json fy7-9-L1-10 (text) and solutions.md (Assumptions): "about 310 K" with the range 30…40 °C is body core temperature. The lesson and L1-03 use 307 K (34 °C) for skin. The order of magnitude is the same either way. — Optionally write "about 307 K" or "about 34 °C" for skin.

## Checked
- Only fy7-9-L1-10 was added. The other 25 exercises are unchanged since my PASS at 92e799ac9ec2be47 and are not re-judged.
- I recomputed with my own script: b / 310 K = 9.35 · 10⁻⁶ m, and for the range 303…313 K the peak is 9.26…9.56 µm. The mantissa is above √10 in every case, so the order of magnitude is 10⁻⁵ m. The solution and the answers.py asserts both give 10⁻⁵ m.
- Distractors are really wrong, and each feedback names the right slip. µm read as nm gives 9.3 · 10⁻⁹ m, order 10⁻⁸ (X-rays). Celsius gives b / 37 = 7.8 · 10⁻⁵ m, order 10⁻⁴, and 310 / 37 = 8.4 ("more than eight times") is right. Multiplying gives b · 310 = 0.90 m, order 10⁰. Exactly one option is correct.
- Physics: Wien's law is used for a body the task declares approximately black in the IR. T is in kelvins. b is the MAFY value given in the task. The result is in the infrared, which matches the lesson's thermal-camera band.
- The solution is complete: the asked quantity, the principle, the assumptions with a range, the formula solved symbolically, a head estimate, a closer calculation, the answer, and a real reasonableness check (the order of magnitude is stable over the range, and the radiation is IR, not visible).
- Notation (λ_max, b, T) matches the brief's lesson. The task stays inside FY7 scope, with no photon and no Stefan–Boltzmann.
- The hash was 8527ec9d491968b6 at the start and at the end.
