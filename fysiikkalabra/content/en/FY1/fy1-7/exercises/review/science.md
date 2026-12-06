VERDICT: PASS
CONTENT-HASH: 4fb1916841fcab2b

## Blocking

## Polish
- exercises.json:143 (fy1-7-L1-10, option $10^{1}$) — now that the task gives $1.29\,\text{kg/m}^3$, "its density is guessed as, say, $0.1\,\text{kg/m}^3$" fits less well; the error is now ignoring the given value. — "Error: the given density is ignored and air is treated as almost weightless, e.g. $0.1\,\text{kg/m}^3$, giving $m = 18\,\text{kg}$." (fi and fi-easy :143 likewise.)
- solutions.md:430 and :441 — with $\rho$ given, the only free assumption is $h$; the reasonableness range could be $h = 2.5\ldots3.5\,\text{m}$ alone ($194\ldots271\,\text{kg}$). The stated $180\ldots270\,\text{kg}$ is still correct and the same power of ten.

## Checked
- Round 2 polish fixed: the task now gives the density of air, $1.29\,\text{kg/m}^3$ (MAFY, 0 °C, normal pressure); fi and fi-easy have the same value.
- Recomputed: $m = \rho A h = 1.29\cdot60\cdot3 = 232\,\text{kg}$, mantissa 2.3 → $10^{2}$, the one correct option. R1 holds. R2: $h = 2.5\ldots3.5\,\text{m}$ gives $194\ldots271\,\text{kg}$ (with $\rho = 1.2$: 180), all $10^{2}$; answers.py asserts this and runs.
- Option $10^{1}$: $0.1\cdot180 = 18\,\text{kg}$ → $10^{1}$. Option $10^{3}$: $h = 30\,\text{m}$ → $2.3\cdot10^{3}\,\text{kg}$. Option $10^{5}$: water, $1.8\cdot10^{5}\,\text{kg}$. Each names a nameable error with the right number.
- The solution's use of $\rho = 1.29\,\text{kg/m}^3$ now agrees with the task text; the 15 °C remark (1.226) is right and does not change the answer.
- Options are short powers of ten and fit 360 px.
- Hash with --exercises --lang en at the start and the end: 4fb1916841fcab2b.
