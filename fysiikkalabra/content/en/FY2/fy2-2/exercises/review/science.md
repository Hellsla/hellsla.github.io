VERDICT: PASS
CONTENT-HASH: b542695c96818401

## Blocking

## Polish
- solutions.md:272 (tea water, Reasonableness): $0.25\,\text{kg}$ of water heated from room temperature ($20\,^\circ\text{C}$) to boiling takes $4190 \cdot 0.25 \cdot 80\,\text{J} \approx 84\,\text{kJ}$. "About $90\,\text{kJ}$" holds only from about $15\,^\circ\text{C}$. Consider "about $80$–$90\,\text{kJ}$". The order-of-magnitude conclusion is right either way (C). The number is given without $Q = cm\Delta T$, so FY3's formula is not brought in.
- solutions.md:241 (fy2-2-L3-05): the symbol $H$ and "burnt fat" remain (my earlier polish, level C). The task's new "pure fat" is right, and it makes the $37\,\text{MJ/kg}$ value fit better.

## Checked
- I ran the hash `--exercises --lang en` at the start and at the end, and both times it was b542695c96818401.
- exercises.json fy2-2-L3-05: the only change is "pure fat". $37\,\text{MJ/kg}$ is the energy content of pure fat, so it is correct. My recomputation gives $(11.45 - 10.35) \cdot 30 : 37 = 0.892\,\text{kg}$. That agrees with answers.py and the solution (0.89 kg).
- solutions.md, Olkiluoto 3 units: the added sentence is true. Six units cover the consumption only on average, because of peak demand and maintenance outages. $790 : 140 = 5.64$, so 6 units, unchanged.
- solutions.md, tea water: the new reasonableness check is a real physical check, unlike the old kettle-time check. The $100\,\text{kJ}$ answer is unchanged, and it is the right order of magnitude (see Polish).
- No guardrail break (A or B) is introduced by the diff, and nothing in it goes beyond FY2's scope.
