VERDICT: PASS
CONTENT-HASH: 5b0af85bbcf972b9

## Blocking
(none)

## Polish
- exercises.json:199 (L1-10) — the mistake value 0,0686 uses 343 m/s, the solution 343,4 m/s — write 0,06868. The 4 % tolerance covers both.

## Checked
- Delta review. The packet hides the teacher-approved change of exercises.json, so it was read from the git diff since the last review: mistake feedback on 13 tasks, nothing else.
- Every mistake value was recomputed from the task text and, apart from the rounding above, equals the file's; each feedback names the error that gives its value.
- L1-04: the added "kahdella, jos ensimmäinen numero on 1" agrees with the lesson's rule; 0,2 cm keeps one figure.
- L2-01: 0,2 : 8,0 = 2,5 %; the field accepts 3 % too, and the whole range (5 %) stays outside the accepted range.
- L2-07: slope 0,30 m/s, inverse 3,3 s/m; the new sentence (the number has no visible meaning until the axes are named) is right.
- L3-01: 0,066 : 2 = 0,033 m/s, reported as 0,43 ± 0,03 m/s; both values are accepted.
- L3-02: 2,4 − 1,0 = 1,4 K/min; the temperature changes differ by 7. L3-03: 4 repeats, 5 without the set-up time.
- L3-04: 0,15 : 0,04 = 3,75; "suhde on karkea" is right, because the difference has one significant figure.
- L1-10: 0,2 : 0,05 = 4 s, 343,4 · 4 = 1373,6 m, rounded up to 1,4 km as a minimum.
- Hash the same at the start and the end.
