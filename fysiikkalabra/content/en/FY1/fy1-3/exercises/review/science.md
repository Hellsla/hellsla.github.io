VERDICT: PASS
CONTENT-HASH: 5d821bf16c5ea413
SCOPE: delta added-exercise from 79c2e65a6cd6b546 base 87104a4405f0

## Blocking

## Polish
- exercises.json:132 and solutions.md:347 — "150 kg, which is hundreds of kilograms" and "the mass of several adults": 150 kg is about one and a half hundred kilograms, or two adults. — Write "well over a hundred kilograms, about two adults".
- solutions.md:347 — a tub filled to the brim usually holds 200–300 l. The stated range 100…250 l is low at the top. The answer does not change: 300 l × 0.998 kg/l gives 299 kg, still $10^{2}$. — Consider the range $100\ldots300\,\textsf{l}$.

## Checked
- Recomputed: $m = \rho V = 998.2 \cdot 0.150 = 149.7\,\text{kg}$, mantissa 1.5, so $10^{2}\,\text{kg}$. This is the one correct option.
- R1: the mantissa 1.5 is outside 2.5…3.5. R2: 100 l and 250 l give 99.8 kg and 250 kg, both $10^{2}$. answers.py asserts this and runs.
- Wrong options: $10^{0}$ (1 l) and $10^{1}$ (one bucket, 10 l) are under-estimates of the volume. $10^{4}$ comes from the litre conversion error, 150 l read as 15 m³, which gives $1.5\cdot10^{4}$ kg. Each feedback names its error and is numerically right.
- The ρ value (MAFY, 20 °C: 998.2 kg/m³) and the conversion $1\,\textsf{l} = 10^{-3}\,\text{m}^3$ are right.
- The formula is stated before substituting. The order-of-magnitude rule is the glossary's.
- The options fit 360 px.
- Hash with --exercises --lang en at the start and the end: 5d821bf16c5ea413.
