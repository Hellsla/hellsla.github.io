VERDICT: PASS
CONTENT-HASH: b1e5cd4d4f6f911d

## Blocking

## Polish
- solutions.md fy6-s2 d) — the task asks whether the protection works, but the answer gives no verdict — add that the fuse is rated correctly for the cable but does not reliably cut off so small an overcurrent.
- solutions.md fy6-s2 d) Reasonableness — "Without a fuse, … 15 W would be": the same 15 W goes to the cable also with the fuse until it blows — drop the condition.
- figures.json — the s2 circuit shows the cable resistance as $R_\text{c}$, but tasks.json and solutions.md use $R_\text{k}$ — use one symbol.
- solutions.md fy6-s2 "Hyväksytään myös" — the lamp voltage in part d) is listed as an optional extra, but the task asks for it — delete the line.

## Checked
- Recomputed every solution number in one script; tasks, solutions and answers.py agree. s1: fit −1.194 V/A and 4.598 V, 0.50 A, 2.0 W, 13 %, 0.08 Ω, 0.06 Ω, drift 0.07 mm/s.
- s2: 2.5 A, 16.7 W; 1.76 A, 10.6 V, 18.7 W, 2.5 W; 4.29 A, 8.57 V, 14.7 W.
- s3: 3.0·10⁵ V/m, 1.8·10⁻⁷ N, 13.4 m/s, 14 %, 3.24·10⁻⁹ N. s4: 14.85 J, 6.86 J, 46.2 %, 26.4 A, 0.30 A.
- Changed text (s2 d, solution and rubric): 4.3 A is 1.36 times the fuse's 3.15 A, so it need not blow for a long time. Right, the same in both files, and in line with chapter fy6-15.
- Criterion points add up to the part's points in all 16 parts.
- Criteria ask only what the task gives and asks; other correct methods are accepted.
- Made-up data is marked as such; no later-course physics; rounding reasons fit the data.
- Capacitor safety statements (stored energy, controlled discharge by a professional) are right.
- Hash read at the start and at the end: unchanged.
