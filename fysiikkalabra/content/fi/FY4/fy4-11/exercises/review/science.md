VERDICT: PASS
CONTENT-HASH: d1d265e9f445bbfd

## Blocking

## Polish
- content/fi/FY4/fy4-11/exercises/solutions.md:241 (L3-04) — the last step shows 14,3 m/s ≈ 52 km/h, but 14,3 · 3,6 = 51,48, which a student rounds to 51 km/h (the unrounded 14,32 m/s gives 51,6 km/h) — show 14,32 m/s.
- content/fi/FY4/fy4-11/exercises/solutions.md:284 (L1-09) — the reasonableness check still says 31 m, while the calculation now shows 31,5 m and the answer 30 m — write "noin 30 m".

## Checked
- Mode: delta. Judged: the changed lines of L3-04 and L1-09 with their whole tasks, solutions and answers.py lines; the other tasks stand on the previous PASS.
- L3-04, new check at 80 km/h: 55 − 26.7 = 28.3 m; v² = 493.8, 2as = 288.7, difference 205.2 m²/s², speed 14.32 m/s = 51.6 km/h. The shown 494, 289 and 205 are right, and 52 km/h agrees with the answer line.
- L3-04, rest recomputed with t_r = 1.2 s and a = 5.1 m/s²: v_max 66.0 km/h (key 66), 75.1 m from 80 km/h, 47.2 m from 60 km/h, μ₀ = 0.52.
- L1-09: 31.46 m with μ = 0.8 and 50.3 m with μ = 0.5. One figure in μ justifies "noin 30 m"; 30 is inside the 5 % tolerance (29.9–33.0 m). My earlier Polish item (31,5 m followed by 31 m in the answer) is fixed in the answer line.
- Captures not opened (text change). Hash the same at the start and the end.
