VERDICT: PASS
CONTENT-HASH: a4c1f653421868ab
SCOPE: delta added-exercise from 5fbfc2593b1770f4 base a8afc1694213

## Blocking

## Polish
- exercises.json:143, :153 and solutions.md:430–440 (fy1-7-L1-10) — the English text uses decimal commas ($0{,}06$, $1{,}29$, $5{,}6$, $1{,}8\cdot10^{5}$, $2{,}5\ldots3{,}5$, $1{,}226$, $2{,}3$). Elsewhere the en set uses decimal points. — Use $0.06$, $1.29$ and so on.
- solutions.md:440 — "the air of a classroom weighs a tenth of" a small car: 232 kg is about a quarter of $10^{3}\,\text{kg}$. — Write "about a quarter".
- solutions.md:440 — "air is a thousand times thinner": $1000/1.29 \approx 780$. This is fine as an order of magnitude.

## Checked
- Recomputed: $m = \rho A h = 1.29 \cdot 60 \cdot 3.0 = 232\,\text{kg}$, mantissa 2.32, so $10^{2}\,\text{kg}$. This is the one correct option.
- R1: the mantissa 2.32 is outside 2.5…3.5. R2: at $h = 2.5\ldots3.5\,\text{m}$ and $\rho = 1.2\ldots1.29\,\text{kg/m}^3$, $m = 180\ldots271\,\text{kg}$, all $10^{2}$. answers.py asserts this and runs. The ranges are defensible.
- Wrong options back-computed: $10^{1}$ needs ρ ≈ 0.056 kg/m³ (23 times smaller); $10^{3}$ needs ρ ≈ 5.6 kg/m³ (4.3 times larger; a tenfold V or ρ error gives $2.3\cdot10^{3}$); $10^{5}$ is the room filled with water, $1.8\cdot10^{5}\,\text{kg}$. All right, and each names an error.
- The air density condition is stated: 1.29 kg/m³ at 0 °C, a warm room is lower, 1.226 kg/m³ at 15 °C (MAFY).
- The solution derives $m = \rho A h$ in symbols before substituting. It is inside the scope of the chapter (density).
- The options fit 360 px.
- Hash with --exercises --lang en at the start and the end: a4c1f653421868ab.
