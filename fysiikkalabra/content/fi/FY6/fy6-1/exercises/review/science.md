VERDICT: PASS
CONTENT-HASH: 6506e0800c86d566
SCOPE: delta added-exercise from 4a6a45e6ddeaa9ce base 7c23a78e2fbb

## Blocking

## Polish
- solutions.md:241 — the range $9{,}5\ldots10{,}5\,\text{mA}$ is only ±5 % around a given value, so it shows R2 only narrowly. This is harmless, because the current is given and the mantissa 6,2 is far from 3. A wider honest range ($8\ldots12\,\text{mA}$) still gives $10^{17}$ ($5{,}0\ldots7{,}5\cdot10^{16}$) — optional.
- solutions.md:201 — L3-05 b) $14{,}5\,\text{h}$ intermediate (carried over; untouched by this change).

## Checked
- Delta only: fy6-1-L1-10 (choices, solution, answers.py lines).
- Law: $Q = It$, $Q = Ne$, so $N = It : e$, as the brief teaches. $e = 1{,}602\cdot10^{-19}\,\text{C}$ is MAFY's value.
- I recomputed it in my own script: $N = 6{,}24\cdot10^{16}$, so the decade is 17. R1: the mantissa 6,24 is not in 2,5…3,5. R2: 9,5 mA and 10,5 mA give $5{,}93$ and $6{,}55\cdot10^{16}$, both $10^{17}$.
- Wrong choices, recomputed: $10\,\mu\text{A}$ gives $6{,}2\cdot10^{13}$ (decade 14), $1{,}0\,\text{mA}$ gives $6{,}2\cdot10^{15}$ (16), $1{,}0\,\text{A}$ gives $6{,}2\cdot10^{18}$ (19). Every stated consequence is right, and so is "sata kertaa vähemmän".
- There is exactly one correct choice, and `answer` matches its text.
- The solution is solved in symbols first, has the conversion 10 mA → 0,010 A, and gives a rounding reason (6,2 > 3). Its reasonableness check is a real comparison.
- answers.py's asserts match my values.
- Hash read at the start and at the end: the same.
