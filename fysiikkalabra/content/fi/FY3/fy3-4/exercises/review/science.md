VERDICT: PASS
CONTENT-HASH: 11e8b3c1e37e8ad7

## Blocking

## Polish
- solutions.md:219 (fy3-4-L1-09) — the conclusion still argues that $9.81\cdot10^{6}$ is closer to $10^{7}$ than to $10^{6}$, while the changed Principle gives the limit 3. Both give $10^{7}$ (C) — "the factor 9.81 is over 3, so $10^{7}\,\text{Pa}$".
- solutions.md:257 (fy3-4-L2-09) — the row substitutes $1.01\cdot10^{5}\,\text{Pa}$ but writes $F = 1013\,\text{N}$; the shown value gives $1010\,\text{N}$ — write $1.013\cdot10^{5}\,\text{Pa}$ or $F \approx 1010\,\text{N}$. The order of magnitude does not change.

## Checked
- Delta: only the Principle of fy3-4-L1-09 changed (the over-3 rule; earlier Polish item resolved). The rest was not reviewed again.
- Recomputed: 1000 · 9.81 · 1000 = 9.81·10^6 Pa, 9.81 > 3 → 10^7 Pa = key.
- Wrong options under the rule: 10 m → 9.8·10^4 → 10^5, 100 m → 10^6, 10 km → 10^8; each matches the solution and exactly one option is correct.
- "A rough calculation is enough" holds: 9.8 is far from the limit 3.
- fy3-4-L2-09 uses the same rule: 1013 N → 10^3 N; the extremes 665 N and 1365 N → 10^3 N.
- answers.py runs. The hash was the same at the start and the end.
