VERDICT: PASS
CONTENT-HASH: c9fbe0149ec09fe8
SCOPE: delta added-exercise from fbca9cb4cd8dd561 base 267855b7335a

## Blocking

## Polish

## Checked
- Delta: only fy7-13-L1-10 was added. It is an order-of-magnitude multiple choice question: 633 nm, d = 0.20 mm, L = 2.0 m.
- Physics: the solution derives Δy = λL/d from the lesson's d sin θ = kλ and tan θ = y/L, with sin θ ≈ tan θ. This is valid here because Δy/L ≈ 0.003. The lesson says the double slit has its bright fringes in the same directions as a grating with the same spacing, so the model is within the brief.
- Recomputed in one script: Δy = 6.33 mm, mantissa 6.3 ≥ 3, so the order of magnitude is 10⁻² m. For L = 1.5–2.5 m, 4.7–7.9 mm, still the same order. This matches answers.py `decade()` and the solution.
- Distractors recomputed: d read as 0.20 m gives 6.3·10⁻⁶ m (order 10⁻⁵); d = 2.0 mm gives 6.3·10⁻⁴ m (order 10⁻³, "less than a millimetre" is right); λ in µm gives 6.3 m (order 10¹). Each feedback names its slip correctly. Exactly one option is correct.
- The solution is complete: given and asked, principle, the symbol result before any numbers, the estimate, the closer calculation, a stated rounding rule and a real reasonableness check (sensitivity to L, small angle).
- Notation (d, λ, L, k, θ) is the same as in the lesson's grating equation.
- Hash c9fbe0149ec09fe8 at the start and at the end.
