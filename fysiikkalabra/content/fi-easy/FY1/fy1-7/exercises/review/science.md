VERDICT: PASS
CONTENT-HASH: c942f4afea97f124
SCOPE: delta added-exercise from 2b99c3fdd1c532c5 base a8afc1694213

## Blocking

## Polish

## Checked
- Round-1 blocker fixed: Oletukset now says the ceiling is about half a door height above the door, $2\,\text{m} + 1\,\text{m} = 3\,\text{m}$, consistent with $h \approx 3\,\text{m}$.
- Round-1 polish fixed: $232\,\text{kg}$ is "noin neljännes" of $10^{3}\,\text{kg}$ (0,23: right); option $10^{1}$ now says "$1\,\text{m}^3$ ilmaa on yli kilon massainen" (mass, not weight).
- Recomputed: $m = \rho A h = 1{,}29\cdot60\cdot3 = 232\,\text{kg}$, mantissa 2,3 → $10^{2}$; R1 holds.
- R2: $h = 2{,}5\ldots3{,}5\,\text{m}$, $\rho = 1{,}2\ldots1{,}29\,\text{kg/m}^3$ → $180\ldots271\,\text{kg}$, all $10^{2}$; ranges defensible (room air at $20\,{}^\circ\text{C}$ ≈ $1{,}20\,\text{kg/m}^3$; MAFY $1{,}29$ at $0\,{}^\circ\text{C}$, $1{,}226$ at $15\,{}^\circ\text{C}$ right).
- Distractors each name an error and compute it right: $10^{1}$ air guessed at $0{,}1\,\text{kg/m}^3$ → $18\,\text{kg}$; $10^{3}$ height $30\,\text{m}$ → $1800\,\text{m}^3$, $2{,}3\cdot10^{3}\,\text{kg}$; $10^{5}$ room full of water → $1{,}8\cdot10^{5}\,\text{kg}$, air about 1/1000 of water.
- Exactly one correct option, matching `answer`.
- Solution: $V = Ah$, $m = \rho A h$ symbolic first, rough then exact, rounding rule, range check; $m = \rho V$ is this chapter's law (FY1 scope).
- answers.py assertion matches my values; options short, fit 360 px.
- Hash the same at start and end.
