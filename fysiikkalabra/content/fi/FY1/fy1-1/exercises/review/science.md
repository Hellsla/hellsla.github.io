VERDICT: PASS
CONTENT-HASH: 9e34f2433aad407c

## Blocking

## Polish
- solutions.md:168 (fy1-1-L2-06, Vastaus) — the reason given for $10^{21}$ is still that 9.46 is "closer to 10 than to 1", while the changed Principle uses the limit 3. Same result here, but as a general rule closeness fails for factors 3…5.5 (C) — write "the factor 9.46 is over 3".
- solutions.md:235 (fy1-1-L1-11, Arvio päässä) — $7\cdot10^{-5}$ is rounded to $10^{-4}$ with no reason given there; the reason (7 > 3) comes only in the next step — add it here.

## Checked
- Delta: only the Principle of fy1-1-L2-06 changed ("nearest power of ten" → "a power of ten", limits about 3 kept). The rest was not reviewed again.
- Recomputed with the factor-3 rule: human 1.7 → 10^0, Earth 1.27 → 10^7, Sun 1.39 → 10^9, Milky Way 9.46 → 10^21 m; difference 21 = key and answers.py.
- The new Principle agrees with the task, the Substitution row and the reasonableness check (9.46e20/1.7 = 5.6e20 → 10^21).
- fy1-1-L1-11 uses the same rule: N = 7·10^5, 7 > 3 → 10^6 = key.
- answers.py runs. The hash was the same at the start and the end.
