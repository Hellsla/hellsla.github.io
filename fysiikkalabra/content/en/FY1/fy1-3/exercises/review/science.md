VERDICT: PASS
CONTENT-HASH: 0316364d9101fcb8

## Blocking

## Polish
- exercises.json:207 (fy1-3-L1-10, option $10^{4}$) — "the tub's volume is assumed to be 10 m³ (a small swimming pool)" is a guess, not a nameable reasoning error. — Use a conversion slip, for example "150 l read as 150 dm³ = 15 m³" (gives $1.5\cdot10^{4}$ kg).
- solutions.md:877 — the range ends at 250 l. A brim-full large tub can hold up to about 300 l, and 300 kg has mantissa 3.0, so the R2 guard would fail. The 250 l cap is defensible for an ordinary tub. — Consider saying "an ordinary tub" in the task.

## Checked
- Recomputed all 21 numeric answers in one script against answers.py and exercises.json. All agree, for example L2-01 4.83 %, L2-05 1.820 s, L3-01 −1.714 %, L3-04 2.41 s (2.48 s with the outlier) and L3-06 0.002464 %. The tolerances fit.
- L1-10: $m = 150\,\textsf{l}\cdot1\,\text{kg/l} = 1.5\cdot10^{2}\,\text{kg}$, so $10^{2}$. This is the one correct option. R1 holds (1.5). R2 holds: 100…250 kg are all $10^{2}$. The answers.py assertion with ρ = 998.2 kg/m³ runs.
- L1-10 options $10^{0}$ (one 1 l bottle) and $10^{1}$ (one 10 l bucket) name errors, and their numbers are right.
- The round 1 polish ("two adults") is fixed: "a couple of adults".
- L3-01: the start and stop delays are given the right signs: reading = true − τ₁ + τ₂.
- L2-08: the difference of the means is 0.06 s, and each range (0.4 s and 0.3 s) is at least five times it. The no-difference-shown wording follows the guardrail.
- L3-04 and L3-05 follow the guardrails on outliers and overlapping intervals.
- The solutions are symbolic first. The reading-uncertainty wording follows the guardrails.
- The options fit 360 px.
- Hash with --exercises --lang en at the start and the end: 0316364d9101fcb8.
