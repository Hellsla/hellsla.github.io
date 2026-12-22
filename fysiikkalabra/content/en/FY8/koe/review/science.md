VERDICT: PASS
CONTENT-HASH: b2b13b9ecb30b69c

## Blocking
None.

## Polish
- fy8-k6 d, Hyväksytään myös: "$29\text{–}33\,\text{mm}$". At $29\,\text{mm}$ the model gives $1.3\,\text{mSv}$ a year, and the key's band ($31.4 \pm 6\,\%$) starts at $29.5\,\text{mm}$. Suggest $30\text{–}33\,\text{mm}$, "when it follows from the student's own $\mu$".
- fy8-k6 d, equation criterion: $\dot{H}_0$ there means the unshielded rate at $3.0\,\text{m}$, but in the solution it is the rate at $1.0\,\text{m}$, and the $3.0\,\text{m}$ rate is $\dot{H}_0/9$. Use $\dot{H}_\text{without}$ in the criterion.
- fy8-k7 e, assumptions criterion: 1 p is given for naming an assumption, but the task does not ask for one. Add "State one assumption."
- fy8-k5 b: the levels are those of a hydrogen atom, while ordinary cold hydrogen gas is molecular. "Cold atomic hydrogen gas" would be exact.
- figures.json, alt text of fy8-k3-graph: "calculated number of decays" should be "number of pulses counted".
- The first four apply to the Finnish and fi-easy versions too.

## Checked
- Full independent review. The hash was b2b13b9ecb30b69c at the start and at the end.
- One script with my own formulas recomputed the numbers of k1–k7 from the task data; all agree with the solutions and answers.py. The k2 extreme lines came from a slope scan: $h = 6.18$–$7.37 \cdot 10^{-34}\,\text{J}\,\text{s}$.
- Previous blocking item (k6 d, row 4) is fixed: $e^{\mu d} = (\dot{H}_0/9)/\dot{H}$ follows from row 3 and leads to row 5.
- k6 d: $d = 31.4\,\text{mm}$. The annual dose is $1.05\,\text{mSv}$ at $31\,\text{mm}$ and $0.94\,\text{mSv}$ at $32\,\text{mm}$, so rounding up is right. The task criteria and k6 e agree with $32\,\text{mm}$.
- k5 b: the new Answer (exact match, smallest $10.2\,\text{eV}$) is right and agrees with the Principle and the criteria.
- k1: exactly one correct option in each item; the distractor explanations and their numbers are right.
- Rubric points add up in every part; totals are 20, 15, 15, 15, 15, 20 and 20 p.
- Definitions, models and their conditions, causality, scope, units, significant figures and accepted methods were judged. Invented data is marked as an example.
- Figures: the three SVGs in solutions.md were rendered without LaTeX typesetting. Points, error bars, lines and readings match the data. fy8-k1-stop was judged from figures.py.
- Not checked: the built English page, and the legal source of the $1\,\text{mSv}$ limit.
