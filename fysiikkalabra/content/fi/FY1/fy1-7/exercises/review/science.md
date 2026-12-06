VERDICT: PASS
CONTENT-HASH: 6477441396225715

## Blocking

## Polish
- exercises.json:143 (fy1-7-L1-10, option $10^{1}\,\text{kg}$): the task now gives $\rho = 1{,}29\,\text{kg/m}^3$, so guessing $0{,}1\,\text{kg/m}^3$ means ignoring the given value. The feedback should say exactly that ("tehtävässä annettu tiheys on jätetty käyttämättä"), not "MAFYn mukaan". The arithmetic ($0{,}1 \cdot 180 = 18\,\text{kg}$) is right.
- solutions.md:407 (L1-10): "ilma on tuhat kertaa vettä ohuempaa". The factor is about 780. "Ohuempaa" could read as "harvempaa" ("noin tuhat kertaa harvempaa").

## Checked
- Round-2 finding fixed: the L1-10 task text gives $\rho = 1{,}29\,\text{kg/m}^3$, and the solution uses the same value. It notes MAFY's $0\,{}^\circ\text{C}$ value and the $15\,{}^\circ\text{C}$ value $1{,}226$.
- L1-10 recomputed: $m = \rho A h = 1{,}29 \cdot 60 \cdot 3 = 232\,\text{kg}$, so $10^{2}$. R1 holds (mantissa 2,3).
- R2 holds: the extremes $1{,}2 \cdot 60 \cdot 2{,}5 = 180$ and $1{,}29 \cdot 60 \cdot 3{,}5 = 271\,\text{kg}$ give mantissas 1,8 and 2,7. The answers.py assert passes. The ranges $h = 2{,}5\ldots3{,}5\,\text{m}$ and $\rho = 1{,}2\ldots1{,}29$ are defensible.
- L1-10 distractors are all right: $h = 30\,\text{m}$ gives $2{,}3\cdot10^{3}$; water gives $1{,}8\cdot10^{5}$. Exactly one option is correct, and its feedback ("satoja kiloja") is right.
- L1-10 solution: symbols first ($m = \rho A h$), the head estimate and then the exact calculation, and a real reasonableness check.
- Recomputed every answer in one script, matching answers.py: L1-01…L1-09, L2-01…L2-10 and L3-01…L3-05 (e.g. 11,3; 94,5; 400; 1800; 920; 1,93; 1,975; 8900; 788; 3,32; 4,42; 71,1; 11,3/9,42/−16,7 %; 39,9).
- L2-09 recomputed: Earth $5493\,\text{kg/m}^3$ (−0,4 % from NASA), Saturn $619$ (−9,9 %). The oblateness explanation is right.
- L2-10 recomputed: the slope is $2{,}700\,\text{kg/l}$, and the prediction $2{,}70 \cdot 9{,}26 = 25{,}0\,\text{kg}$.
- L2-05 and L2-06 fits: slopes 2,706 and 0,9205, intercept 85 g. L2-03 figure description: 40 → 50 ml.
- The multiple-choice feedback of L1-06 and L1-07 is right, the L2-08 order B, D, A, C is right, and the scope stays inside FY1 (ρ = m/V, linear model).
- The content hash is the same at the start and the end.
