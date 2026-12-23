VERDICT: PASS
CONTENT-HASH: 71e5a2e80bf99d92
SCOPE: delta added-exercise from 30e34ca50690ea4b base 80871a5bf658

## Blocking

## Polish
- exercises/solutions.md (L2-11, Järkevyys) — "Todellinen auringonvalo sisältää kaikkia aallonpituuksia" could add that most of the 700 W/m² is visible and near-infrared light with photons of 1–3 eV, so the one-wavelength model does not shift the order of magnitude. Optional.
- Earlier polish items (L1-10 Kaava row, the L3-03 symbol, the ±10 nm reading in L2-10, the source of 544 nm, the answers.py comment) are still open. They were not part of this change.

## Checked
- Hash 71e5a2e80bf99d92 at the start and the end. The delta is only `fy8-1-L2-11`. The task uses E = hc/λ and P = NE, which the lesson teaches, so it is in scope.
- Own recompute: E = 3,61·10⁻¹⁹ J (2,25 eV) and N = 1,94·10²¹ s⁻¹. The mantissa is 1,9 < 3, so the answer is 10²¹. The choice marked correct is right.
- Defensible range: 600 W with 500 nm gives 1,51·10²¹ and 800 W with 600 nm gives 2,42·10²¹. Both round to 10²¹, the same as the reference estimate. The head estimate of 2·10²¹ also rounds to 10²¹.
- Wrong choices: energy left in eV gives 700/2,25 = 3,1·10² (mantissa 3,1 ≥ 3, so 10³ ✓). Per cm² gives 1,94·10¹⁷ (10¹⁷ ✓). Using λ = 550·10⁻⁶ m gives 1,94·10²⁴ (10²⁴ ✓). Each feedback names its error correctly.
- Reason feedbacks: the units argument (W·J against s⁻¹) is right, and so are the 3·10² and 1,9·10²¹ values.
- The comparison "3 mmol fotoneja sekunnissa" is right: 1,94·10²¹/N_A = 3,2·10⁻³ mol.
- The solution is complete: symbols first, conversions, substitution, rounding reason, and a range check.
- The answers.py guard `_oom_fy8_1_L2_11` runs without an assertion error and matches my values.
