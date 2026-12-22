VERDICT: PASS
CONTENT-HASH: 8217bed182aa7d58
SCOPE: delta added-exercise from 7fda86c22f2d15e3 base 7c23a78e2fbb

## Blocking

## Polish
- exercises.json fy6-7-L2-10, choice $10^{6}\,\text{J}$ feedback — "converting two hours wrongly to minutes, $2\,\text{h} = 120\,\text{min}$" calls a correct conversion wrong; the error is using minutes as seconds (same wording in the Finnish source) — e.g. "converting two hours to minutes, $120\,\text{min}$, and then using the number as seconds".

## Checked
- fy6-7-L2-10 (en): answer $10^{8}\,\text{J}$, tolerance, level, choice texts and correct flags equal the Finnish exercise; every number in feedback and solution equals the Finnish one (scripted comparison).
- Recomputed: $E = Pt = 8000\,\text{W} \cdot 7200\,\text{s} = 5.76\cdot10^{7}\,\text{J}$ → $10^{8}\,\text{J}$; R1 holds (5.76), R2 holds (1.5…2.5 h: $4.3\cdot10^{7}$…$7.2\cdot10^{7}\,\text{J}$, same decade).
- Distractors: $1.6\cdot10^{4}$ (2 s), $9.6\cdot10^{5}$ (120 s), $5.8\cdot10^{10}\,\text{J}$ (kilo twice) each in its stated decade; "more than three orders of magnitude" right (factor 3600).
- Reasons: exactly one correct; power vs energy feedback right ($\text{J/s}$).
- Solution: $E = Pt$ symbolic first, kWh→J with MAFY factor, comparison car $3.9\cdot10^{5}\,\text{J}$, ratio ≈ 150 correct.
