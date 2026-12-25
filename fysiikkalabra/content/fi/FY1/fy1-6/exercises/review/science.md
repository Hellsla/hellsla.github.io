VERDICT: PASS
CONTENT-HASH: fe74e3c41ace681e

## Blocking
(none)

## Polish
- exercises.json:497–498 (L3-04) — the mistake values 37,9135 and 163,758 are computed from the ball's measured 3,93 m/s, but the task and the feedback speak of the model's 3,924 m/s — use 37,97 and 163,4. The 3 % tolerance catches the student's value either way.

## Checked
- Delta review. The packet hides the teacher-approved change of exercises.json, so it was read from the git diff since the last review: mistake feedback on 13 tasks, nothing else.
- Every mistake value was recomputed from the task text; all but the two above are equal to the file's, and each feedback names the error that gives its value.
- The values ½gt² (3,14 m; 12,96 m; 66,78 m) are named as distances, which is right.
- L2-02: A 4 m/s², B 8 m/s², so 20 : 8 = 2,5 s; the inverted ratio gives 10 s.
- L2-07: 2,00 and 4,505 m/s, g = 2,505 : 0,255 = 9,82 m/s²; one gate only gives 7,83.
- L3-05: t₀ = 0,65 − 0,50 = 0,15 s; the new rounding reason (decimals decide in a difference) is right.
- Order-of-magnitude task: 19,62 m/s = 1,96·10^1, below the limit 3, so 10^1 m/s.
- No mistake value lies within the accepted range of an answer.
- Hash the same at the start and the end.
