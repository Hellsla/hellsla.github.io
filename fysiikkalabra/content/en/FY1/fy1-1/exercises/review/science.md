VERDICT: PASS
CONTENT-HASH: 51ea5c9e09ad0244

## Blocking

## Polish
- solutions.md:176 (fy1-1-L2-06, Answer) — the reason given for $10^{21}$ is still that 9.46 is "closer to 10 than to 1", while the changed Principle uses the limit 3. Same result here, but as a general rule closeness fails for factors 3…5.5 (C) — write "the factor 9.46 is over 3".
- exercises.json:156 (fy1-1-L1-11, option $10^{4}$) — "counted as four steps" is not a natural slip; the back-computed diameter is right — name a slip a student really makes, for example the hair taken as $10^{-6}\,\text{m}$.

## Checked
- Delta: only the Principle of fy1-1-L2-06 changed ("nearest power of ten" → "a power of ten", limits about 3 kept). The rest was not reviewed again.
- Recomputed with the factor-3 rule: human 1.7 → 10^0, Earth 1.27 → 10^7, Sun 1.39 → 10^9, Milky Way 9.46 → 10^21 m; difference 21 = key and answers.py.
- The new Principle agrees with the task, the Substitution row and the reasonableness check (9.46e20/1.7 = 5.6e20 → 10^21).
- fy1-1-L1-11 uses the same rule: N = 7·10^5, 7 > 3 → 10^6 = key.
- answers.py runs. The hash was the same at the start and the end.
