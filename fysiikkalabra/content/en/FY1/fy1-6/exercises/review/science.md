VERDICT: PASS
CONTENT-HASH: 0b9049e31ab75fc1

## Blocking

## Polish
- exercises.json:147 (fy1-6-L1-10, option $10^{-1}$; unchanged since the last review) — "This would need a speed of $v = t/g$": $t/g$ has the unit s³/m, not m/s. — "The error: $t$ divided by $g$, $2.0 : 9.81 \approx 0.2$; besides, the unit would not be m/s."

## Checked
- Delta: L1-09 and L3-01 (task, solution, answers.py). The figure entries in the diff are approvals only.
- L1-09: $t = v/g = 4.0/1.622 = 2.466\,\text{s}$, rounded to 2.5 s. The rounded answer is 1.4 % off, and $g = 1.62$ gives 2.469 s: both are inside the 4 % tolerance.
- L1-09: the conditions are stated (from rest, no air resistance). The formula is solved for $t$ before substitution, and the check $1.6 \cdot 2.5 = 4\,\text{m/s}$ is right. The table hint still fits.
- L3-01: $\Delta v = g(t_1 - t_2) = 9.81 \cdot 0.50 = 4.905\,\text{m/s}$, rounded to 4.9 m/s (0.1 % off, tolerance 2 %).
- L3-01: the difference is 4.905 m/s with the heavier ball's fall time at 0, 1.5 and 3 s, so "does not change" is right. The vacuum and the start from rest are stated, and the masses are correctly unused.
- L3-01: the lighter ball has fallen for 2.0 s, about 20 m, which is possible in a large vacuum chamber.
- L3-01 stays inside FY1: only $v = gt$, no fall distance, forces or relative motion needed.
- All 19 numeric answers in exercises.json agree with the answers.py output, allowing for rounding.
- Hash with --exercises --lang en at the start and the end: 0b9049e31ab75fc1.
