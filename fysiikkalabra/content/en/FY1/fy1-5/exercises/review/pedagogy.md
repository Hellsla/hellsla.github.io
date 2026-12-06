VERDICT: FAIL
CONTENT-HASH: eb884e16c2ccb082

## Blocking
- exercises.json fy1-5-L2-09, choice $10^{7}\,\text{s}$ feedback — the error now computes ($36\cdot3600\cdot60\approx7.8\cdot10^{6}\,\text{s}$), but "a speed of only about $0.03\,\text{km/h}$" is wrong: $180\,\text{km}/(7.8\cdot10^{6}\,\text{s})\approx0.083\,\text{km/h}$ (and $10^{7}\,\text{s}$ gives $0.065\,\text{km/h}$) — write "about $0.08\,\text{km/h}$".
- Same item, reason "Walking speed is about $5\,\text{m/s}$" feedback — it says the reasoning leads to option $10^{4}\,\text{s}$ with $3.6\cdot10^{4}\,\text{s}$, but by the solution's own rule (factor above 3 rounds up) that is $10^{5}\,\text{s}$, the correct option; the consequence contradicts the option map — fix: say it gives $3.6\cdot10^{4}\,\text{s}$, only $10\,\text{h}$, and that the speed is $18\,\text{km/h}$, a cyclist, not a walker.

## Polish
- Round 1 polish fixed: the snail remark, the 36 h vs 36 min wording of the $10^{3}$ option, the Reasonableness sentence.
- The $10^{4}\,\text{s}$ feedback ("$3.6\,\text{h}$, about $1.3\cdot10^{4}\,\text{s}$") is fine.

## Checked
- Level 2 fits: t = s/v, hour to second conversion, an assumed speed; no repeat of the worked example.
- Rules: 4…6 km/h gives 1.1…1.6·10^5 s (R2); reference mantissa 1.3 (R1).
- Options $10^{3}$ (60 for 3600) and $10^{4}$ (50 km/h) compute correctly.
- Reasons product and unit omission name real errors with correct consequences.
- Solution has all seven steps; options and reasons fit 360 px.
