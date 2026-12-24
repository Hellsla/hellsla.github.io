VERDICT: PASS
CONTENT-HASH: aed020b49e2e365d

Delta review of the wording of the collision data task, the bumper figure without the answer, the chart picture of a bounce and the tolerances of s7 and s8; the rest not re-judged.

## Blocking
None.

## Polish
- s8 b starts from the impulse of part a, and s7 d from the friction force of part b, but neither says so, and both now show an answer field. A correct method from a wrong a or b is then marked wrong, against the rule that a continuation has no field. Proposal: add ("fy9-sailymislait-s8", "b") and ("fy9-sailymislait-s7", "d") to scripts/practice.py LONG_CHECK_SKIP (outside this unit's hash).

## Checked
- Recomputed: s7 2.039 m, −15 J, 2.5 N, 5.0 and 6.325 m/s, d 5.0 m/s; s8 5.4 N s, 12.558 m/s, 33.91 J, 8.038 m, −6.49 J, 0.998 N.
- Tolerance 3 % typed on the page: 2.0, 2.04, 5.0, 5.4, 12.6 and 13 accepted; 4.1, 6.0 and 20 (s7 a), 5.5 (s7 d, friction not scaled with the mass), 10.8 and 5400 (s8 a) rejected; 12 (s8 b) is "close".
- Data task: 0.03456 J and 0.02016 J, 41.7 %; the energies are not nearly equal, so the new wording is right.
- Bumper figure: both areas 2/π · 80 N · 0.0393 s = 2/π · 20 N · 0.157 s = 2.0 N s; peaks and durations agree with the correct option; neither figure nor description gives the equality away.
- Bounce picture: the ball touches the wall, the wall's force points away from the wall with its tip on the ball, v towards and v′ away from the wall.
- The plain Finnish text has the same changed numbers as the other two languages (answers and tolerances compared by script).
