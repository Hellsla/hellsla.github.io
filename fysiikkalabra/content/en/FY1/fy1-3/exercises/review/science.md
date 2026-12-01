VERDICT: FAIL
CONTENT-HASH: c5a86e55f51cb916

## Blocking
- exercises.json:313 and solutions.md:250 (fy1-3-L2-08) — A: says the spread of each series is "more than five times" the 0.06 s difference. The heavy-ball range is 14.5 − 14.2 = 0.3 s, which is exactly 5 × 0.06 s, not more (the light ball's is 0.4 s ≈ 6.7×). — Write "at least five times" (or "five to seven times") in both places.

## Polish
- solutions.md:117 (fy1-3-L3-01) — The rounding reason "two significant figures like the delays" does not fit: the limiting datum is Δt_sys = −0.06 s, a difference known only to one figure. Either justify −1.7 % differently (for example, the delays are stated as exact) or note that −2 % is also acceptable. With the current tolerance of 0.03, −2 % is marked wrong.

## Checked
- Recomputed in one script with my own formulas, against answers.py.
- L2-08: the table data gives means 14.30 s and 14.36 s, difference 0.06 s, ranges 0.4 s and 0.3 s (ratios 6.7 and 5.0).
- L2-08: exactly one correct option, and the "cannot be shown ≠ proven equal" wording follows the guardrail.
- L3-01: Δt_sys = τ2 − τ1 = −0.06 s, t_true = 3.44 s + 0.06 s = 3.50 s, ε = −1.714 %. answers.py gives −1.7143, which matches. The sign convention (reading − true) and the mechanism (a late start shortens the reading, a late stop lengthens it) are right; the check 3.50 → 3.44 is a real check.
- L3-03: the conversions 80.5 mm = 8.05 cm and 0.0809 m = 8.09 cm are right. Mean 8.06 cm, Δx_sys = 0.06 cm, half-range 0.025 cm ≈ 0.03 cm. The systematic error is about 2.4× the scatter, so "clearly larger" holds; answers.py matches.
- L3-06 (was L2-09, moved to level 3 unchanged): t = 730 km / c = 2.435 ms, Δt/t = 2.464·10⁻⁵ = 0.002464 %, cΔt = 18.0 m; answers.py matches.
- Level counts after the move are 9 / 8 / 6, 23 in all, above the FY1 minimums (5/4/3, 20). The new L3-06 is truly level 3 (data, reasoning, an unfamiliar context).
- The unit and tolerance changes (L3-01: % with 0.03) fit the answer.
- Hash c5a86e55f51cb916 (--exercises --lang en) is the same at start and end.
