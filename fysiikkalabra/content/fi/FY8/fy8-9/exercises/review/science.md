VERDICT: PASS
CONTENT-HASH: 92e0ca98cf9cb786
SCOPE: delta added-exercise from de43697090264b53 base 80871a5bf658

## Blocking

## Polish
- exercises/solutions.md (fy8-9-L2-11, Järkevyys) — the lower end of the stated range, 100 g, gives 3,17·10³ Bq, mantissa 3,2. That is still 10⁴ by the rule, but it sits close to the boundary. A narrower stated range (for example 120…160 g) would give a clearer margin. Optional.
- "kirjallisuudessa … noin 4 kBq" — give the source behind a link, as the values rule asks for a value MAFY does not have.

## Checked
- Hash 92e0ca98cf9cb786 at the start and the end. The delta is only `fy8-9-L2-11`. It uses A = λN and λ = ln 2/T½ (in the lesson) plus the mole count (prior knowledge), so it is in scope at level 2.
- Data: the K-40 abundance 0,0117 %, T½ = 1,25·10⁹ a, M = 39,1 g/mol and 140 g of potassium in an adult are realistic.
- Own recompute: N = 2,52·10²⁰, λ = 1,76·10⁻¹⁷ s⁻¹, A = 4,43·10³ Bq. The mantissa is 4,4 ≥ 3, so the answer is 10⁴ Bq. The choice marked correct is right.
- Range: 100…180 g gives 3,17·10³…5,70·10³ Bq. Both ends round to 10⁴, and so do the reference value and the head estimate of 4·10³.
- Wrong choices:
  - 0,0117 used as the fraction gives 4,4·10⁵ (10⁶ ✓).
  - All potassium radioactive gives 3,8·10⁷ (10⁸ ✓); 1/1,17·10⁻⁴ = 8547, so "1 atom in 8500" is right.
  - T in years gives 1,4·10¹¹ per year (10¹¹ ✓), and the per-second conversion in the feedback is right.
- The four reason feedbacks state the right numbers (4,4·10⁵, 3,8·10⁷, 1,4·10¹¹ a⁻¹ = 4,4·10³ s⁻¹).
- The solution is complete: symbols first, the year-to-second conversion shown, the rounding reason given.
- The answers.py guard runs without an assertion error.
