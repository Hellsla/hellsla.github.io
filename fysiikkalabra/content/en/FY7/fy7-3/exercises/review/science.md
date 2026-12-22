VERDICT: PASS
CONTENT-HASH: 26fdcbd4f04f618e
SCOPE: delta added-exercise from 49a7923421663c15 base 267855b7335a

## Blocking

## Polish

## Checked
- The only addition is fy7-3-L1-09. The law is the long-coil formula B = μ₀NI/l, used inside the coil. The task states the condition ("A long coil") and the solution's Assumptions do too. The task is within the lesson's teaching.
- I recomputed the answer myself: B = 4π·10⁻⁷ · 500 · 2.0 / 0.25 = 5.03·10⁻³ T, and log₁₀ = −2.30, so the order of magnitude is 10⁻². The key `10^{-2} T` is right.
- The distractors give 2.5·10⁻⁶ T (N/l left out), 5.0·10⁻⁵ T (l read as 25 m) and 0.50 T (l read as 0.25 cm). These round to 10⁻⁶, 10⁻⁴ and 10⁰. Each is a distinct wrong decade, and each feedback names the error that produces it. Exactly one option is correct.
- The reasonableness range in the solution checks out: 450–550 turns over 0.23–0.28 m give 4.04–6.01 mT, all in the 10⁻² decade (the factor stays above √10). The field is about 100 times the Earth's 50 µT.
- The mental estimate (μ₀ ≈ 10⁻⁶ and NI/l = 4000 A/m give about 4·10⁻³ T) is honestly marked as needing the exact calculation, because 4 sits near the rounding threshold. The 3 used as the threshold in the text and in `decade()` agrees with √10 ≈ 3.16 for every value here.
- answers.py: the new asserts (reference value, the extremes and the three wrong options) pass when the file runs. No new printed key is added, which fits a multiple-choice task. The tolerance field has no effect on a choice item.
- Notation (μ₀, N, I, l, Vs/(Am)) and the lesson's μ₀ value are the same as in the brief's lesson.
- The exercises hash 26fdcbd4f04f618e was identical at the start and at the end.
