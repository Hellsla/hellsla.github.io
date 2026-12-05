VERDICT: PASS
CONTENT-HASH: a4c1f653421868ab
SCOPE: delta added-exercise from 5fbfc2593b1770f4 base a8afc1694213

## Blocking
- none

## Polish
- exercises.json and solutions.md fy1-7-L1-10 (3 places each): English text uses the decimal comma (`1{,}29`, `0{,}06`, `2{,}5\ldots3{,}5`); the English version uses a decimal point like the rest of the set. Fix: replace `{,}` with `.`. Do this before publication.
- Reference value $232\,\text{kg}$ (mantissa 2.3) and the stated extreme $270\,\text{kg}$ (2.7) are near the "about 3" boundary, and a $4\,\text{m}$ ceiling would give $3.1\cdot10^{2}$. The range $2.5...3.5\,\text{m}$ is defensible, but say "a classroom ceiling is not over $3.5\,\text{m}$".
- $10^{1}$ and $10^{3}$ feedback compute the needed density correctly but name the error only vaguely ("check the volume or density"); name it, e.g. "area times height forgotten, using $60$ instead of $180\,\text{m}^3$".
- Reasonableness: "air is a thousand times thinner than water" should read "about a thousand times less dense".

## Checked
- Level 1: $V = Ah$, $m = \rho V$ with MAFY density; a context every student knows.
- The $10^{5}$ distractor (water density) is a clear, nameable error with correct arithmetic ($1.8\cdot10^{5}\,\text{kg}$); $0.06$ and $5.6\,\text{kg/m}^3$ checks pass.
- Solution has all seven steps, symbols first; the room temperature remark is accurate.
- Options fit 360 px.
