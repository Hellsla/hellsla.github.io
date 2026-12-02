VERDICT: PASS
CONTENT-HASH: 23c2983a3073bdec
Mode: delta (round 1; change under review: commit 89e3d13be1, k5 c density interval "todennäköisesti" in solutions.md and the rubric detail, k7 d nominal area mass "oletetaan tarkaksi"; previous PASS 26b1711cf5753b06)

## Blocking
- none

## Polish
- Carried over, unchanged: k5 c has a number in the symbolic row ($2 \cdot 0{,}5\,\text{ml}$); k6 b says "noin $1\,\%$" for $1{,}4\,\%$ (C).

## Checked
- Diff (`git show 89e3d13be1 -- content/fi/FY1/koe lessons/FY1/koe`): two lines in solutions.md and one rubric `detail` in tasks.json. It is the only commit on the exam since the PASS at 26b1711cf5753b06. answers.py, figures.py and every number are unchanged.
- k5 c: the interval comes from the extreme values $96\,\text{g}/13{,}5\,\text{cm}^3 = 7{,}11$ and $96\,\text{g}/11{,}5\,\text{cm}^3 = 8{,}35\,\text{g/cm}^3$ (answers.py `fy1-k5-c-min/max` agree). "Todennäköisesti" is a fair qualifier for a range taken from the reading uncertainties: it is not a guaranteed bound, and it says nothing false. Brass at $8{,}5\,\text{g/cm}^3$ is still outside even the unrounded upper bound $8{,}35$, so "epätodennäköinen, mutta vain niukasti" holds. The rubric detail and the solution now use the same wording (consistency).
- k7 d: the task gives $80\,\text{g/m}^2$ as a label value. Saying that it is assumed exact, without the manufacturer's tolerance, states the condition (this resolves my earlier Polish item, B-type wording). Recomputed: $\rho = 0{,}080\,\text{kg}/(1{,}02\cdot10^{-4}\,\text{m}^3) = 784\,\text{kg/m}^3$. The thickness uncertainty is $2/102 \approx 2\,\%$, which gives $\Delta\rho \approx 15\,\text{kg/m}^3$; "noin $20$" and rounding to tens are justified. The rubric (5 criteria, 5 p) is unaffected.
- practice.py check: OK. The hash was 23c2983a3073bdec both at the start and at the end.
