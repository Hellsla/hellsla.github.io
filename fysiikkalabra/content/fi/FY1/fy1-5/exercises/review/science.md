VERDICT: FAIL
CONTENT-HASH: f59b521b9d2bcb3b

## Blocking
- solutions.md:99 (fy1-5-L3-01, Vastaus) — A: the line reads "$7{,}9\,\text{a}$ … kolme merkitsevää numeroa", but 7,9 has two significant figures. The reason given (40,0 AU, 60,0 AU and 12,0 km/s all have three figures; the difference 20,0 AU also has three) supports three. The answer and its stated precision contradict each other. — Write $7{,}90\,\text{a}$ in the Vastaus and Järkevyys lines and set `answer` 7.90 in exercises.json, or keep 7,9 and give a real reason for two figures.

## Polish
- solutions.md (fy1-5-L3-01, Periaate) — "Auringon vetovoima hidastaa sitä hieman": at 40–60 AU the slowdown over 7,9 a is about 0,6 km/s, about 5 % of 12,0 km/s, which is more than at Voyager's distance. "Hieman" is still fair, and the task states the assumption, so this is no error. A later author should not reuse the claim that the slowdown is negligible.

## Checked
- One script recomputed L3-01: 20,0 AU · 149 597 870,7 km = 2,9920·10⁹ km; ÷ 12,0 km/s = 2,4933·10⁸ s; ÷ 31 557 600 s/a = 7,9008 a. answers.py gives 7.900784, the same.
- `unit` "a" is the SI-accepted year symbol, used the same way in the task text. Tolerance 0.02 holds 7,90 and 7,9.
- The Kaava step starts from Δs = s − s0 and v = Δs/t and solves symbolically to t = (s − s0)/v before any number is substituted.
- The Järkevyys step is a real check: 12 km/s · 3,16·10⁷ s ≈ 3,8·10⁸ km ≈ 2,5 AU per year, so 20 AU takes about 8 a.
- The task is a fictional probe and no longer repeats the worked example's Voyager data. There is no invented "measured" value: the task calls the result a model value.
- The rest of answers.py was rerun: every other answer is unchanged from the version I passed.
- The hash was the same at the start and at the end.
