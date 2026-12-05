VERDICT: PASS
CONTENT-HASH: 15b4107cf77a4056
SCOPE: delta added-exercise from 1b97c23add0385c7 base a8afc1694213

## Blocking

## Polish
- solutions.md:254 — the reasonableness check says "an atom is about $10^{5}$ times smaller than a hair, five steps", but the answer is $7\cdot10^{5}$, order of magnitude $10^{6}$. This can confuse a student. — Say "about $7\cdot10^{5}$ (close to $10^{6}$) times smaller".
- exercises.json:169 — "$7\cdot10^{-13}\,\text{m}$ … almost the size of a nucleus": a nucleus is $10^{-15}\ldots10^{-14}\,\text{m}$, so this is still 50–700 times larger. — Drop "almost the size of a nucleus" or say "between an atom and a nucleus".
- exercises.json:156 and :169 — the feedback computes what the option would need, but it does not name a reasoning error a student could make, as the 10⁴ feedback does (misread exponent difference). — Name one if possible, for example "the exponents added instead of subtracted".

## Checked
- Recomputed: $N = 7\cdot10^{-5}/10^{-10} = 7.0\cdot10^{5}$, mantissa 7.0 > 3, so $10^{6}$. This is the one correct option.
- R1: the mantissa 7.0 is outside 2.5…3.5. R2: the extremes $4.5\cdot10^{5}$ and $1.1\cdot10^{6}$ both round to $10^{6}$. answers.py asserts both and runs.
- The ranges are defensible: hair $50\ldots100\,\mu\text{m}$, H atom $\approx1.06\cdot10^{-10}\,\text{m}$.
- Wrong options back-computed: $7\cdot10^{-7}$ (×7000), $7\cdot10^{-9}$ (×70) and $7\cdot10^{-13}\,\text{m}$ (÷143) are all right.
- The solution derives $N = d_\text{hair}/d_\text{atom}$ from $d_\text{hair} = N d_\text{atom}$ before substituting. The order-of-magnitude rule (a > 3) is as in the glossary.
- The task is inside FY1 scope (scales of matter).
- The options are short powers of ten and fit 360 px.
- Hash with --exercises --lang en at the start and the end: 15b4107cf77a4056.
