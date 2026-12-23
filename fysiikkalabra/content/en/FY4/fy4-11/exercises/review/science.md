VERDICT: PASS
CONTENT-HASH: aa583dafede9ddbe

## Blocking

## Polish
- content/en/FY4/fy4-11/exercises/solutions.md:304 (L1-09, reasonableness) — ABS braking on dry asphalt is still written $\mu \approx 0.9$, though it is static friction like the values now renamed — $\mu_0 \approx 0.9$.
- content/en/FY4/fy4-11/exercises/exercises.json:107 and 145 (L1-08, L2-02) — the task says only "coefficient of friction", the solution's Given says coefficient of static friction — the same term in the task.
- content/en/FY4/fy4-11/exercises/solutions.md:256–257 (not new) — the speed at the obstacle is 51.5 km/h with unrounded values, so "about 51" comes from the rounded 14.3 m/s — "about 52", or leave as the approximation it is.

## Checked
- Delta only: μ → μ₀ and F_μ → F_μ0 in the grip-limited braking tasks, "highway speed", and the reason in the crash-test check.
- Model: braking as hard as the grip allows without sliding is maximum static friction, F_μ0 = μ₀N, as the lesson's derivation says. The change is right.
- The locked-wheel task L1-09 keeps μ and F_μ (sliding friction), also right.
- Recomputed: 0.75·9.81 = 7.36 m/s²; 131.1 m; 0.30·9.81 = 2.94 m/s²; 5.1/9.81 = 0.52; 9/9.81 = 0.92; 1.5/9.81 = 0.15; 186.8 m; collision speed 69 km/h. All agree.
- Derivation: μ₀mg = ma gives a = μ₀g and s = v₀²/(2μ₀g) on a horizontal road without air resistance; both conditions stand in the tasks.
- Crash-test check: the mean 6.6 m/s is below 7.5 m/s because the speed falls from 15.0 to 5.6 m/s in the first half; the new reason is true, the old one was not sufficient.
- No answer, unit or tolerance changed.
