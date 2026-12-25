VERDICT: PASS
CONTENT-HASH: 6d06eeab04bc0a7a

## Blocking
(none)

## Polish
- solutions.md:178 (L3-04) — the field now accepts 4, but the answer gives only about 3,8 — add that 4 is also accepted, because the difference 0,04 s has one significant figure.

## Checked
- Delta review of the easy Finnish diff: the tolerances of L2-07 and L3-04.
- L2-07: tolerance 4 % accepts 0,288–0,312 m/s. My least-squares slope is 0,2995 m/s, and through the origin 0,3005 m/s; a line read by eye can give 0,29 or 0,31, so the width suits a graph reading. The inverse 3,3 stays outside.
- L3-04: 0,15 : 0,04 = 3,75; tolerance 7 % accepts 3,49–4,01, so 3,8 and the one-figure 4 pass. The difference 0,04 s has one figure and the solution calls the ratio rough, so the width is justified.
- L3-04: the inverted ratio 0,267 stays far outside.
- answers.py still gives 0,3 and 3,75; answers, units, data and solutions are unchanged.
- Hash the same at the start and the end.
