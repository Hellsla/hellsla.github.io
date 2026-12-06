VERDICT: FAIL
CONTENT-HASH: 275d3ee5e35974d6

## Blocking
- content/fi/FY1/fy1-7/exercises/exercises.json:132 (fy1-7-L1-10) — A (scope and assessment): the task cannot be answered without the density of air. The task does not give it. The lesson's density table has no gas (pine to gold), and nothing else in the lesson supplies it. A level-1 student without that value can only guess between $10^{1}$ and $10^{2}$, so the task tests prior knowledge the course does not teach. This is the same issue as round 1 of fy1-3-L1-10. — Give the value in the task ("Ilman tiheys huoneenlämmössä on noin $1{,}2\,\text{kg/m}^3$"), or make it a MAFY lookup with a hint, as L1-09 is. Then rewrite the $10^{1}$ feedback so it names a calculation error, for example the density misread as $0{,}12$, or the height taken as $0{,}3\,\text{m}$.

## Polish
- exercises.json:143 (L1-10, $10^{1}$ feedback) — "MAFYn mukaan ilman tiheys on $1{,}29\,\text{kg/m}^3$" is the value at $0\,{}^\circ\text{C}$, and the condition is not stated. The solution does state it. Add "$0\,{}^\circ\text{C}$:ssa", or use about $1{,}2\,\text{kg/m}^3$ at room temperature.
- solutions.md:392 (L1-10, Oletukset) — The height range 2,5…3,5 m is defensible. A 4 m classroom in an old school would give $310\,\text{kg}$, which is $10^{3}$. A note that the result is near the edge would make R2 honest.
- solutions.md (L3-05, Vastaus) — "massa $520\,\text{g}$ … tarkkoja arvoja" is not supported for a measured casting. The three significant figures still hold, because $520 - 270 = 250$.

## Checked
- Recomputed all 22 numeric answers in one script with my own formulas. Every one agrees with answers.py:
  - L2-05: fit through the origin, 2,705.
  - L2-06: slope 920,5 kg/m³, intercept 85,0 g.
  - L2-09: Earth 5493 kg/m³ (−0,4 %); Saturn 619 kg/m³ (−9,9 %).
  - L2-10: 2700 kg/m³; prediction 25,0 kg.
  - L3-04: 11,3 g/cm³ against 9,42 g/cm³, −16,7 %.
  - L3-05: 39,9 cm³.
- L1-10 numbers: $1{,}29\cdot180 = 232\,\text{kg}$ gives $10^{2}$, and R1 holds (mantissa 2,3). The extremes 180 kg and 271 kg both give $10^{2}$ (R2). The $10^{3}$ distractor (30 m height, 2322 kg) and the $10^{5}$ distractor (a room of water, $1{,}8\cdot10^{5}$ kg) are right and each names its error.
- L2-09 physics: the oblateness explanation is right. Earth's equatorial sphere overestimates the volume by about 0,3 %, consistent with the 0,4 % gap. The counterexamples in b) match the table.
- L3-01 b) is right: only the copper body must be hollow. L3-02 b) is right: the plain mean is too large, and bubbles lower the density.
- The cylinders-read figure shows 40 ml and 50 ml on a 2 ml scale, as the solution reads.
- L2-08 order: B 0,90, D 1,2, A 2,7, C 9,0 g/cm³. Right.
- Every solution is solved symbolically first, with conversions shown and rounding justified by the limiting datum.
- 360 px layout passed in the deterministic checks.
