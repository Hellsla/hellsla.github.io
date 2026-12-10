VERDICT: FAIL
CONTENT-HASH: dda5cfb664e0ee6d

## Blocking
- content/fi/FY4/fy4-2/exercises/exercises.json:153 (L1-10, option $10^{2}\,\text{m}$ feedback) — A, kinematics error: "jo kymmenessä sekunnissa kone kulkee keskinopeudella $35\,\text{m/s}$ noin $350\,\text{m}$". $35\,\text{m/s}$ is the mean speed over the whole $25\,\text{s}$. In the first $10\,\text{s}$ the plane reaches only $28\,\text{m/s}$, its mean speed there is $14\,\text{m/s}$ and it covers $\tfrac12 \cdot 2{,}8 \cdot 10^2 \approx 140\,\text{m}$. So the feedback applies the whole-run mean speed to part of the run, which contradicts the uniformly accelerated model the task teaches. — Fix: argue over the whole run, e.g. "Nopeus kertoo matkan sekunnissa: keskinopeudella $35\,\text{m/s}$ kone kulkee $25\,\text{s}$:ssa noin $875\,\text{m}$, lähes kilometrin."

## Polish
- exercises.json:149 (L1-10, option $10^{0}\,\text{m}$ feedback) — the option means about $1\,\text{m}$, but the check uses $10\,\text{m}$ ($v \approx 7{,}5\,\text{m/s}$). The numbers are right, but the check would fit the option better at the option's own value, "matkalla noin $3\,\text{m}$ … $v \approx 4\,\text{m/s}$", or with "jopa $10\,\text{m}$:n matkalla" said outright.
- solutions.md (L1-10 Järkevyys) — "arvio on lähin mahdollinen alaraja" is unclear. Suggested wording: "tasaisen kiihtyvyyden malli antaa pelkän kiihdytysmatkan; kiitotiessä on lisäksi varmuusvara".

## Checked
- Delta: L1-10 added (exercises.json, solutions.md, answers.py); figures pick-east/-west/-up/-zero are approvals only, with no drawing change in the diff.
- L1-10 recomputed: $s = \tfrac12 v t = 875\,\text{m}$, mantissa $8{,}75$ → $10^{3}\,\text{m}$. R1 holds (mantissa not in $2{,}5\ldots3{,}5$). R2 holds: $t = 22\ldots28\,\text{s}$ gives $770\ldots980\,\text{m}$, all $10^{3}$.
- Decade of each wrong option: $a = 2{,}8$ → $10^{0}$; $70$ → $10^{2}$; $\tfrac12 \cdot 70 \cdot 25^2 = 2{,}19\cdot10^{4}$ → $10^{4}$. Each matches its option, and the $10^{4}$ feedback ("$22\,\text{km}$") is right.
- Exactly one choice is correct. Its feedback ($\bar v = 35\,\text{m/s}$, $875\,\text{m}$) agrees with the solution and answers.py.
- The solution states its assumptions, the symbolic $s = \tfrac12 v t$, the mental estimate, the exact calculation and a range check. The model ($v_0 = 0$, constant $a$) is the lesson's, with $a \approx 2{,}8\,\text{m/s}^2$, which is realistic for an airliner.
- Hash dda5cfb664e0ee6d at start and end.
