VERDICT: PASS
CONTENT-HASH: 3b11673506d768b8

## Blocking

## Polish
- lessons/FY8/fy8-7/answers.py:30 — the comment still says that 1.8 J is not accepted, but with the new tolerance it is — update the comment.

## Checked
- Delta review: the tolerance of L3-01 changed from 2 % to 3 %; earlier checks stand.
- L3-01 recomputed: half of 1.0·10¹⁹ ions, one 550 nm photon each, 1.806 J. The question is "at least", so the shown answer 1.9 J is rounded up, and the solution gives the right reason.
- The key 1.855 with 3 % accepts 1.80 to 1.91 J: the calculated limit 1.806, the rounded 1.81 and 1.9, and now also 1.8. A student who writes 1.8 has the right physics and only rounds the other way, so accepting it leaves no wrong picture; the solution still explains why the limit is rounded up. The commit names a teacher decision (B 903) for this range; I did not find its record on this branch.
- The mistake value 3.612 J (every ion lifted) is far outside the new range, so its feedback still shows.
- The Finnish set has the same key and tolerance; all numbers of the set compared by script: the same.
