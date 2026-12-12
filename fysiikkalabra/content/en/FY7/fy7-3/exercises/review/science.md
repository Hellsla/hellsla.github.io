VERDICT: PASS
CONTENT-HASH: 3edb10572fbf429a
SCOPE: delta added-exercise from 49a7923421663c15 base 267855b7335a

## Blocking

## Polish
- solutions.md fy7-3-L1-09 "Estimate in your head": with μ0 ≈ 1·10⁻⁶ the estimate lands at 4·10⁻³ T, so it cannot decide between 10⁻³ and 10⁻² and hands the decision to the exact calculation. Using μ0 ≈ 1.3·10⁻⁶ (4π ≈ 12.6) gives 5·10⁻³ T in the head, so the mental estimate decides on its own.

## Checked
- Added fy7-3-L1-09, recomputed with my own formula: B = μ0NI/l = 1.2566e-6 · 500 · 2.0 / 0.25 = 5.03e-3 T. The mantissa 5.0 is above 3 (and above sqrt 10), so the order of magnitude is 10^-2 T. Exactly one choice is correct.
- Distractors recomputed: N/l omitted gives μ0I = 2.51e-6 T (10^-6); l taken as 25 m gives 5.03e-5 T (10^-4); l taken as 0.25 cm gives 0.503 T (10^0). Each feedback names that mistake and the right number.
- Model condition stated: a long coil, nearly uniform inside, and the formula holds away from the ends. This matches the lesson's model and FY7 scope.
- The solution has given values, the principle, symbols first, the exact calculation, the rounding rule and a real check: N 450–550 and l 0.23–0.28 m give 4.0–6.0 mT, the same decade. About 100 times the Earth's field is right (5.0 mT against 50 µT).
- answers.py: `ref`, `lo`, `hi` and the asserts implement the same physics and reproduce my values.
- Hash the same at start and end.
