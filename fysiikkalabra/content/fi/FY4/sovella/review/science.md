VERDICT: PASS
CONTENT-HASH: d063b07795a84415

## Blocking

## Polish
- solutions.md:403 (s3 e) — the calculated value is called a lower limit; that holds only if the friction coefficient and the locked wheels are as given (the next two bullets) — say "for this assumption alone".
- solutions.md:392 (s3 d, Principle) — "only when a force acts" — more exact: "only when the net force is not zero".
- solutions.md:378 (s3 b) — kinetic energy "goes into" crumpling — say that it becomes mainly internal energy.
- solutions.md:336 (s2, accepted methods) — the quoted tick has "yksikköineen", the page tick has the accepted "yksiköineen" — quote the tick as the page shows it.

## Checked
- Delta review: only the change since hash 1ecc895f71e7e765 was read (commit e1f0236d30): fy4-s1 e, "laskujen toistaminen" -> "mäenlaskujen toistaminen" in tasks.json, with the nearby s1 text as context. Physics, data, answers and points are unchanged. solutions.md (e) still says "laskujen toistaminen", which reads correctly there. The files at c136763753 give the old hash: nothing else hashed differs.
- Not re-read now; Polish and the items below come from the earlier full reading (hash 1ecc895f71e7e765), which covered every task, rubric and solution in this language.
- Own script: all 10 answers lie inside their tolerances. s1 μ 0.030 and 0.045 (own least-squares slopes 0.390 and 0.245 m/s²), a₀ 0.449 m/s², μ 0.024; s2 17.2 m/s, 29.1 N, 13.6 m/s; s3 7.86 m/s, 13.6 m/s (49 km/h), 4455 N = 6.7 times the weight.
- s1: the two tables fit together: integrating a = 0.449 − 0.00432v² from 2.10 m/s gives 5.19 m/s at 8 s (table 5.23), so the correction of 0.006 is sound. Air resistance overestimates A more than B, so the conclusion stands; repeating does not remove a systematic error.
- s2 d: with only part of the resistance growing with mass, the speed is 11.2–13.6 m/s; neither is given as a safe maximum.
- s3: friction during the collision at most 2600 N·s (11 %), v_B at most 15.2 m/s; under 40 km/h would need μ below 0.50; energy 158 → 91 kJ (42 %).
- Rubrics: 19 + 14 + 16 = 49 points, sums right; other methods accepted; invented and simulated data marked.
- Figures drawn from the code and the collision picture opened: skier forces, components and a right; momentum arrows equal, velocity ratio 0.58. Built page not opened.
- Scope: FY4 only. practice.py check OK.
