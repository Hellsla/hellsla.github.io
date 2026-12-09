VERDICT: PASS
CONTENT-HASH: b1da79545a8547c3
SCOPE: delta added-exercise from 58ff29a1ecb104bc base 7c23a78e2fbb

## Blocking

## Polish
- solutions.md:290 — the drop is right for one conductor: $1{,}12\,\Omega \cdot 10\,\text{A} \approx 11\,\text{V}$. Comparing it with $230\,\text{V}$ ("noin 5 %") suggests a whole extension cord, but current flows out and back, so a real cord loses about $22\,\text{V}$ (about 10 %). Either say "yhdessä johtimessa; koko johdossa kaksinkertaisesti" or drop the percentage.
- exercises.json (L2-09, choice $10^{2}\,\Omega$) — the error "$10^{-4}$ instead of $10^{-3}$ before squaring" is numerically consistent ($(10^{-4})^2 = 10^{-8}$), but it is an unlikely slip. This is optional.
- exercises.json L2-08 "esimerkkimittaus" and the prose Kaava steps (carried over; untouched by this change).

## Checked
- Delta only: fy6-3-L2-09 (choices, reasons, solution, answers.py lines).
- Law: $R = \rho l : A$, the brief's form. MAFY copper $1{,}678\cdot10^{-8}\,\Omega\text{m}$; the feedback's $1{,}7\cdot10^{-8}$ is the lesson's table value, so there is no conflict.
- I recomputed it: $R = 1{,}12\,\Omega$, decade 0. R1: the mantissa 1,12. R2: $l = 90\ldots110\,\text{m}$ gives $1{,}01\ldots1{,}23\,\Omega$. Other standard areas (1,0 and 2,5 mm²) and 50 m also stay at $10^{0}$, so the result is robust.
- Wrong choices: $A = 1{,}5\cdot10^{-3}$, $10^{-8}$ and $10^{-10}\,\text{m}^2$ give $1{,}1\cdot10^{-3}$, $112$ and $1{,}1\cdot10^{4}\,\Omega$ (decades −3, 2, 4). The wire diameter at $1{,}5\cdot10^{-10}\,\text{m}^2$ is $14\,\mu\text{m}$, which fits "noin $10\,\mu\text{m}$, hiusta ohuempi".
- Reasons: exactly one is correct. The wrong ones are really wrong, and their feedback is right (the $10^{-3}$ conversion gives $10^{-3}\,\Omega$).
- The solution is symbolic first, has the mm² conversion stated, and gives a rounding reason.
- Hash read at the start and at the end: the same.
