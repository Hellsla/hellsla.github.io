VERDICT: PASS
CONTENT-HASH: 75cdb9ca4bf05630
SCOPE: delta added-exercise from ebd2b2eccc7c4e3b base a8afc1694213

## Blocking

## Polish
- content/fi/FY1/fy1-7/exercises/solutions.md:397 (fy1-7-L1-10) — "katto on oven yläpuolella lähes puolitoista oven korkeutta" reads as 2 m + 3 m = 5 m. Meant: the ceiling is about 1,5 door heights from the floor. Write "katto on noin puolentoista oven korkeudella".
- solutions.md:397 — for room air the 0 °C value 1,29 kg/m³ is used, then the 15 °C value is given beside it. MAFY at 20 °C (1,20 kg/m³) is the natural classroom value and gives 217 kg, the same $10^{2}$.
- solutions.md:407 — "luokan ilma painaa kymmenesosan" a small car: 232 kg / 1000 kg ≈ 0,23, about a quarter. True only as an order of magnitude. Write "noin neljäsosan".
- exercises.json (L1-10, options $10^{1}$ and $10^{3}$) — the $10^{1}$ feedback names no reasoning error (for example forgetting the height, 60 × 1,29 = 77 kg). The $10^{3}$ feedback's "tarkista … kymmenkertaistunut" is vague.
- solutions.md (Järkevyys) — the upper extreme 271 kg (mantissa 2,7) lies near the edge. It is still $10^{2}$, but a 70 m² room 3,5 m high would give $10^{3}$. Fine, since the area is given.

## Checked
- Recomputed: $m = \rho A h = 1{,}29 \cdot 60 \cdot 3{,}0 = 232\,\text{kg}$ → $10^{2}$. The extremes give 180 kg and 271 kg, both $10^{2}$ (R2). The mantissa 2,32 satisfies R1. answers.py runs and its asserts hold.
- Distractor numbers right: $10/180 = 0{,}056\,\text{kg/m}^3$ (23 times too small); $10^{3}/180 = 5{,}6\,\text{kg/m}^3$ (4,3×); water $1{,}8\cdot10^{5}$ kg → $10^{5}$; air ≈ 1/775 of water's density, so "noin tuhannesosa" is right.
- Exactly one option is correct. $m = \rho V$, $V = Ah$ solved in symbols first. Inside the chapter *Tiheys*.
- Layout at 360 px passed in the deterministic checks.
- The hash was 75cdb9ca4bf05630 at the start and at the end.
