VERDICT: PASS
CONTENT-HASH: cf0e7028a4fd0b99

## Blocking

## Polish
- exercises/solutions.md:287, 290 (L3-05) — the graph reading gives the deceleration as 1.96 m/s², the substitution now uses 1.958 m/s² without having shown it — write 1.958 m/s² where the slope is calculated.

## Checked
- Mode: delta. Read the diff, the whole tasks and solutions of L3-01, L3-04 and L3-05, and answers.py; the other tasks rest on the previous PASS.
- L3-01 recomputed: v' = 1.990 m/s; h = 20.185 cm unrounded, 20.18 cm from the shown 1.990 m/s, so 0.2018 m is right; answer 20 cm and the key 20.185 (2 %) unchanged.
- The answers.py change is in a comment only; the printed value is the same.
- L3-05 recomputed: (0.88 − 0.41)/0.24 = 1.958 m/s²; F = 0.60 · 1.958 = 1.175 N; the old 1.96 would have given 1.176 N.
- L3-04: only the heading "Model answer" changed. Recomputed 72.5, 79.4 and 85.8 km/h for μ = 0.50, 0.60 and 0.70; the conclusion holds.
- Captures not opened (the change is text and numbers). Hash the same at the start and the end.
