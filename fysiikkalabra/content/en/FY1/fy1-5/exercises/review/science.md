VERDICT: FAIL
CONTENT-HASH: 8ac232cc84dea79a

## Blocking
- solutions.md:99 (fy1-5-L3-01, Answer) — A: the line reads "$7.9\,\text{a}$ … three significant figures", but 7.9 has two significant figures. The reason given (40.0 AU, 60.0 AU and 12.0 km/s all have three figures; 20.0 AU has three) supports three. — Write $7.90\,\text{a}$ in Answer and Reasonableness and set `answer` 7.90 in exercises.json, or justify two figures. (Same fix as fi and fi-easy.)

## Polish
- solutions.md (fy1-5-L3-01, Principle) — "the Sun's gravity slows it slightly": at 40–60 AU the slowdown is about 0.6 km/s over 7.9 years, about 5 %. "Slightly" is fair because the task states the constant-speed assumption.

## Checked
- One script recomputed L3-01: 20.0 AU · 149 597 870.7 km = 2.9920·10⁹ km; ÷ 12.0 km/s = 2.4933·10⁸ s; ÷ 31 557 600 s/a = 7.9008 a. answers.py gives 7.900784, the same.
- `answer`, `unit` ("a") and `tolerance` match the Finnish set, and the task text uses the same data.
- The Formula step solves symbolically to t = (s − s0)/v before any substitution.
- The Reasonableness step is a real order-of-magnitude check: about 2.5 AU per year, so 20 AU takes about 8 years.
- No data is presented as measured: the task calls the result a model value.
- The hash was the same at the start and at the end.
