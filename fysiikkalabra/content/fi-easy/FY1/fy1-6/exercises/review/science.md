VERDICT: PASS
CONTENT-HASH: a8af2dcef791f7aa
SCOPE: delta added-exercise from bc97a94bff1baa00 base a8afc1694213

## Blocking

## Polish
- content/fi-easy/FY1/fy1-6/exercises/solutions.md:233 (fy1-6-L1-10) — "(matka noin $20\,\text{m}$)" uses $s = \tfrac12 g t^2$, which FY1 does not teach; the number is right ($19{,}6\,\text{m}$), but a student cannot check it here. Optional: drop the parenthesis or say "sillan korkeus muutamia kymmeniä metrejä".
- solutions.md (Oletukset) — "Ajan mittaustulos voi olla välillä $1{,}95\ldots2{,}05\,\text{s}$" reads the given $2{,}0\,\text{s}$ as a measurement; fine, but say "jos aika on mitattu" for clarity.

## Checked
- Recomputed in one script: $v = g t = 9{,}81\,\text{m/s}^2\cdot2{,}0\,\text{s} = 19{,}6\,\text{m/s}$, mantissa 1,96 → $10^{1}\,\text{m/s}$ (R1 holds).
- R2: $t = 1{,}95\ldots2{,}05\,\text{s}$, $g = 9{,}81\ldots10\,\text{m/s}^2$ give $19{,}1\ldots20{,}5\,\text{m/s}$, all $10^{1}$.
- Exactly one correct option, matching `answer`.
- Distractors each name an error and compute it: $t/g = 0{,}20\,\text{m/s}$ ($10^{-1}$); $g$ ignored, $v \approx t$ ($10^{0}$); result in cm/s $1962$ read as m/s ($10^{3}$); $10^{3}\,\text{m/s} = 3600\,\text{km/h}$, faster than sound: right.
- Conditions stated in the task: from rest, air resistance ignored, so $v = gt$ holds (the lesson's model).
- $19{,}6\,\text{m/s} = 70{,}6\,\text{km/h}$ ("noin 70", "noin 71" both fair).
- answers.py assertion matches; hash the same at start and end.
