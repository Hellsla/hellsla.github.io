VERDICT: PASS
CONTENT-HASH: 3ddc6d9c62138761

## Blocking

## Polish

## Checked
- The round 1 blocking item is fixed. Reason 4 feedback (exercises.json:354) now reads "about 2.5 times the distance to the Moon": $9.6\cdot10^{8}/3.84\cdot10^{8} = 2.50$. The Finnish line 354 is fixed too ("noin $2{,}5$ kertaa Kuun etäisyys").
- The round 1 polish is fixed. solutions.md now compares 10 cm with a circuit board, not the chip.
- Recomputed: $s = c/f = 0.0937\,\text{m}$, mantissa 9.4, so $10^{-1}\,\text{m}$. This is the one correct option. $t = 1/f = 3.125\cdot10^{-10}\,\text{s}$.
- R1 holds (mantissa 9.4). R2: at 2.5…4.0 GHz, $s = 0.075\ldots0.120\,\text{m}$, which is $10^{-1}$ at both ends. answers.py runs and its assertion holds.
- Wrong options: km/s left unconverted gives $9.4\cdot10^{-5}$, so $10^{-4}$. Giga taken as $10^{10}$ gives $9.4\cdot10^{-3}$, so $10^{-2}$. Giga taken as $10^{8}$ gives 0.94, so $10^{0}$. Each names its error and its number is right.
- Reasons: $cf$ has unit m/s², and 94 mm ≫ 1 mm. Exactly one reason is correct.
- The L1 conversion line (GHz → 1/s) is right.
- The options and reasons are short and fit 360 px.
- Hash with --exercises --lang en at the start and the end: 3ddc6d9c62138761.
