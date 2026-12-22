VERDICT: PASS
CONTENT-HASH: 069cbf585df4df44
SCOPE: delta added-exercise from 8949e6264e0fa425 base 80871a5bf658

## Blocking

## Polish
- exercises/exercises.json (fy8-13-L1-09) — "6,0 Gy on useimmille ihmisille kuolettava" holds without medical care. Adding "ilman hoitoa" would make it exact. Optional.
- The earlier polish items (the L3-04 check value, the L2-02 limit wording, the L2-10 half-value layer) are still open. They were not part of this change.

## Checked
- Hash 069cbf585df4df44 at the start and the end. The delta is only `fy8-13-L1-09`. D = E/m is in the lesson, and level 1 fits.
- Own recompute: E = Dm = 6,0 J/kg · 70 kg = 420 J. The mantissa is 4,2 ≥ 3, so the answer is 10³ J. The choice marked correct is right.
- Range: 60…80 kg gives 360…480 J (mantissa 3,6…4,8). Both ends round to 10³, as do the reference value and the head estimate of 4·10², which the solution correctly takes to 10³.
- Wrong choices:
  - D/m gives 0,086, mantissa 8,6 (10⁻¹ ✓), and Gy/kg is the right wrong unit.
  - The bare 6,0 gives 10¹ ✓.
  - Mass in grams gives 4,2·10⁵ (10⁶ ✓).
- Comparison: ΔT = 420/(4190 · 70) = 1,4·10⁻³ K is right. The conclusion that the harm comes from ionisation breaking molecules, not from heating, is right and fits the lesson.
- The solution is complete: symbols first, no conversion needed (stated), rounding reason, range check.
- The answers.py guard runs without an assertion error.
