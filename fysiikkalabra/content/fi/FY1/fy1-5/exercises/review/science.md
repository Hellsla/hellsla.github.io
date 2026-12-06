VERDICT: FAIL
CONTENT-HASH: d408b9a3e6bd7ef0

## Blocking
- content/fi/FY1/fy1-5/exercises/exercises.json:247 (fy1-5-L2-09, option $10^{7}\,\text{s}$) — A: the feedback says this time "vaatisi vauhdin vain noin $0{,}03\,\text{km/h}$". The time it computes, $7{,}8\cdot10^{6}\,\text{s} = 2160\,\text{h}$, gives $180\,\text{km} : 2160\,\text{h} = 0{,}083\,\text{km/h}$. Even $10^{7}\,\text{s}$ gives $0{,}065\,\text{km/h}$. — Write "noin $0{,}08\,\text{km/h}$".
- exercises.json:266–267 (L2-09, reason "Kävelyvauhti on noin $5\,\text{m/s}$") — A: the feedback says this reasoning "johtaisi vaihtoehtoon $10^{4}\,\text{s}$: $t = 3{,}6\cdot10^{4}\,\text{s}$". The mantissa 3,6 is over 3, so by the rule this set uses (the glossary, the solution's "kerroin alle 3", R1) $3{,}6\cdot10^{4}$ rounds to $10^{5}$. Round 1 already noted this. — Say instead that the reasoning gives $3{,}6\cdot10^{4}\,\text{s}$, which happens to round to $10^{5}$, but the speed is wrong by a factor of 3,6. Or drop the "johtaisi" clause.

## Polish
- exercises.json:238 (option $10^{4}\,\text{s}$) — "auton vauhti on otettu kävelyvauhdiksi" can be named, but it is not a likely calculation error.

## Checked
- Round-1 blocking finding is fixed. The $10^{7}$ feedback now names the right chain, $36\cdot3600\cdot60 = 7{,}8\cdot10^{6}\,\text{s}$, which gives $10^{7}$ (the speed it states is wrong; see Blocking).
- Recomputed: $t = s/v = 180\,\text{km} : 5\,\text{km/h} = 36\,\text{h} = 1{,}296\cdot10^{5}\,\text{s}$, so $10^{5}$; R1 holds (mantissa 1,3). The extremes 6 and 4 km/h give $1{,}08\cdot10^{5}$ and $1{,}62\cdot10^{5}\,\text{s}$, both $10^{5}$ (R2). answers.py runs and its assert holds.
- The $10^{3}$ feedback is right: 17 min, about 650 km/h, $36\cdot60 = 2160$ gives $10^{3}$.
- The $10^{4}$ feedback is right: 50 km/h gives 3,6 h $= 1{,}3\cdot10^{4}\,\text{s}$.
- The 18 km/h wording has changed to "tavallisen pyöräilyn vauhtia" and is right.
- Reasons: exactly one is correct, and the unit argument ($\text{km}^2/\text{h}$) is right.
- The solution is complete and solved in symbols first. Its range of 4…6 km/h for walking speed is defensible.
- Diff L1-08 and L1-09: only the units became LaTeX.
