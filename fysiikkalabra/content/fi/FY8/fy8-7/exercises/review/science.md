VERDICT: PASS
CONTENT-HASH: 3802afd5412ba948

## Blocking

## Polish
- exercises.json (L3-01) — the key 1.855 J is an offset between the limit and the rounded answer, not the computed value; keep the explaining comment in answers.py with it.

## Checked
- Delta review: the only change is the tolerance of L3-01, 0.02 → 0.03. Unchanged tasks stand on the earlier PASS.
- L3-01 recomputed: N/2 = 5,0 · 10¹⁸ ions, one 550 nm photon 3,6118 · 10⁻¹⁹ J, limit E = 1,8059 J.
- The relative tolerance now accepts 1,799–1,911 J: the limit 1,81 J, the shown answer 1,9 J and also 1,80 J. The value 1,80 J is 0,3 % under the limit, a rounding of it and not a different physical result; the caller says the teacher approved this range (B 903). I did not open the approval record.
- The solution still says why "vähintään" is rounded up to 1,9 J and gives the limit 1,81 J, so the rule is taught although 1,80 J passes.
- The mistake value 3,612 J (all ions lifted) stays far outside the accepted range.
- The answer check itself was not run this time; the range is computed from key and tolerance.
- The figures `rate-task` and `rate-task2` are unchanged and were not looked at again.
- Hash read once, after the last change of the set.
