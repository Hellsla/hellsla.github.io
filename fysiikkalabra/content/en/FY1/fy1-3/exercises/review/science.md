VERDICT: PASS
CONTENT-HASH: f63269a296553f75

## Blocking

## Polish
- solutions.md (fy1-3-L3-01, Answer) — The rounding reason names the reading 3.44 s and the true time 3.50 s, but the limiting datum is Δt_sys = −0.06 s (one significant figure as a difference). It is acceptable because −2 % is explicitly accepted and the tolerance 0.17 (relative) admits it (|−2 − (−1.714)| / 1.714 = 0.167). A clause "the delays are taken as exact" would make −1.7 % fully justified.

## Checked
- Recomputed in one script with my own formulas, compared with answers.py: L3-01 Δt_sys = 0.12 − 0.18 = −0.06 s, t_true = 3.50 s, ε = −1.714 % (answers.py −1.7143); L3-03 0.0600 cm; L3-06 0.002464 % (c = 2.998·10⁸ vs exact c differs only in the 5th figure), c·Δt = 18.0 m.
- L2-08 previous blocker fixed: ranges 14.5 − 14.1 = 0.4 s and 14.5 − 14.2 = 0.3 s (table rows recomputed; sums 71.5 s and 71.8 s give 14.30 s and 14.36 s), ratios 6.7 and 5.0, so "at least five times" is right in exercises.json:313 and solutions.md:250.
- L2-08 task text now asks for the spread comparison, so the solution asks nothing the task does not; exactly one correct option; "cannot be shown, not proven equal" follows the guardrail. The over-precise option's reworded feedback is correct.
- L3-01 new task: the reading 3.44 s is given, the asked quantity (percentage of the true time, with sign) matches the formula ε = Δt_sys / t_true · 100 %; symbolic chain first; the check 3.50 → 3.44 is real; sign convention and mechanism right.
- L3-03 now mixed units: 80.5 mm = 8.05 cm, 0.0809 m = 8.09 cm; part b) half-range 0.025 cm, systematic error 2.4× it ("about twice … clearly larger" holds); answer field takes a), answers.py converts the units itself.
- L3-06 (former L2-09) moved unchanged; no stale L2-09 id left in exercises, solutions or answers.py.
- Level counts 9 / 8 / 6, 23 in all, above the FY1 minimums 5/4/3, 20.
- Hash f63269a296553f75 (--exercises --lang en) is the same at start and end.
