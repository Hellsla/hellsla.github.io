VERDICT: PASS
CONTENT-HASH: 3f6f9ae0220a597b

## Blocking

## Polish
- solutions.md:410 (L1-10, Järkevyys): "ilma on tuhat kertaa vettä ohuempaa". The ratio is about 780 (1000/1,29), so "noin tuhat kertaa" is safer. "Ohuempaa" could read as "harvempaa". This was already noted last round and is not blocking.
- exercises.json:157 (L1-10, option $10^{5}$): "noin tuhannesosa veden tiheydestä" is right as an order of magnitude (1/775). Adding "noin" here is already enough; no change needed unless the solution's wording above changes.

## Checked
- Round-3 fix 1: the task text now gives the density ($1{,}29\,\text{kg/m}^3$) before the question, which is the last sentence.
- Round-3 fix 2: the $10^{1}$ feedback names a real slip, height 0,3 m instead of 3 m. Recomputed: $V = 60 \cdot 0{,}3 = 18\,\text{m}^3$ and $m = 1{,}29 \cdot 18 = 23{,}2\,\text{kg}$, so $2{,}3\cdot10^{1}$. It is the mirror of the $10^{3}$ distractor (30 m gives $2322\,\text{kg}$). Both are factor-ten slips with their consequence computed.
- Round-3 fix 3: the solution's Oletukset now says the density is "annettu" and keeps the condition (normal pressure, $0\,{}^\circ\text{C}$) and MAFY's $15\,{}^\circ\text{C}$ value of $1{,}226$.
- Recomputed: the reference is $1{,}29 \cdot 60 \cdot 3 = 232\,\text{kg}$, so $10^{2}$. R1 holds (mantissa 2,3 is outside 2,5…3,5).
- R2 holds: the extremes are $1{,}2 \cdot 60 \cdot 2{,}5 = 180\,\text{kg}$ and $1{,}29 \cdot 60 \cdot 3{,}5 = 271\,\text{kg}$, both $10^{2}$. The answers.py asserts run and pass.
- The ranges are defensible: $h = 2{,}5\ldots3{,}5\,\text{m}$, and $\rho$ is $1{,}2\ldots1{,}29$ (warmer room versus the given $0\,{}^\circ\text{C}$ value).
- Exactly one option is correct, and every distractor's feedback names a nameable error and computes it ($10^{1}$ height /10, $10^{3}$ height ×10, $10^{5}$ water instead of air: $1{,}8\cdot10^{5}\,\text{kg}$).
- The solution states the symbols first ($m = \rho A h$), gives a head estimate and then the exact value, and ends with a real reasonableness check (a quarter of a small car's mass).
- The scope stays inside FY1 ($m = \rho V$, powers of ten). Notation matches the lesson.
- The content hash is the same at the start and the end.
