VERDICT: FAIL
CONTENT-HASH: 6f7a659eeb7948be

## Blocking
- content/fi-easy/FY1/fy1-7/exercises/solutions.md:410 (fy1-7-L1-10, Oletukset) — A: "katto on oven yläpuolella vielä puolitoista oven korkeutta" gives $2\,\text{m} + 1{,}5\cdot2\,\text{m} = 5\,\text{m}$, which contradicts $h \approx 3\,\text{m}$ in the same paragraph. — Write "katto on noin puolitoista kertaa oven korkeudella" (or "noin metrin oven yläpuolella").

## Polish
- solutions.md:420 — "luokan ilma painaa kymmenesosan siitä": $232\,\text{kg}$ is about a quarter of $10^{3}\,\text{kg}$; write "noin neljänneksen" (or compare with "kolme aikuista").
- exercises.json:143 — "$1\,\text{m}^3$ ilmaa painaa jo yli kilon": "painaa" for a mass; "sen massa on yli kilogramman".

## Checked
- Recomputed in one script: $m = \rho A h = 1{,}29\,\text{kg/m}^3\cdot60\,\text{m}^2\cdot3\,\text{m} = 232\,\text{kg}$, mantissa 2,32 → $10^{2}\,\text{kg}$ (R1 holds: outside 2,5…3,5).
- R2: $h = 2{,}5\ldots3{,}5\,\text{m}$, $\rho = 1{,}2\ldots1{,}29\,\text{kg/m}^3$ give $180\ldots271\,\text{kg}$, all $10^{2}$; ranges realistic (room air at $20\,{}^\circ\text{C}$ ≈ $1{,}20\,\text{kg/m}^3$).
- MAFY air density $1{,}29\,\text{kg/m}^3$ (0 °C, normal pressure) and $1{,}226\,\text{kg/m}^3$ at $15\,{}^\circ\text{C}$ right.
- Exactly one correct option, matching `answer`.
- Distractors: $10^{1}$ → $\rho = 0{,}056\,\text{kg/m}^3$, 23 × too small ("noin 20": right); $10^{3}$ → $5{,}6\,\text{kg/m}^3$, 4,3 × ("nelinkertainen": right), named as a factor-10 slip; $10^{5}$ = room full of water $1{,}8\cdot10^{5}\,\text{kg}$: right.
- Solution: $V = Ah$, $m = \rho A h$ symbolic first; rounding rule and range check present.
- answers.py assertion matches; hash the same at start and end.
