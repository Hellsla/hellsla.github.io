VERDICT: PASS
CONTENT-HASH: 4f0c198c0f70befe

## Blocking

## Polish
- content/fi/FY1/fy1-6/exercises/exercises.json:156 (fy1-6-L1-10, option $10^{3}\,\text{m/s}$) — The feedback's own numbers are right: $1962\,\text{cm/s}$, and $10^{3}\,\text{m/s} = 3600\,\text{km/h}$ is above the speed of sound. But "computed in cm/s" is not a likely student error. Something like $v = g\,t^2\cdot\ldots$, or a mix-up of km/h, would be closer to how students go wrong.
- solutions.md:221 (L1-10, Oletukset) — "$g = 9{,}81\ldots10\,\text{m/s}^2$" is a rounding, not a range of physical values. Since $t$ is given, R2 holds trivially. It would be clearer to give only the time range.
- solutions.md (L2-07, Sijoitus) — $v_2$ is rounded to $4{,}50\,\text{m/s}$ before the subtraction, which gives $9{,}80$, while answers.py gives $9{,}82$. This is within tolerance and the stated answer $9{,}8$ is unaffected. Carry 4,505 through the calculation.

## Checked
- Recomputed all 23 answers in one script with my own formulas, and every one agrees with answers.py:
  - L1-01…L1-05, L1-08 and L1-09: $v = g t$, $g = \Delta v/\Delta t$ and unit conversions.
  - L2-05 (least-squares slope 9,74, intercept 0,01 m/s) and L2-06 ($b/k = 0{,}20\,\text{s}$).
  - L2-07 (9,82) and L3-04 (62,0 %).
  - L3-05 ($t_0 = 0{,}15\,\text{s}$; ratios 7,5, 8,9 and 9,2).
- New L1-10: $v = 19{,}6\,\text{m/s}$ gives $10^{1}$, and R1 holds (mantissa 1,96). The extremes 19,1 and 20,5 m/s both give $10^{1}$ (R2).
- L1-10 distractors are each tied to a named error, and the numbers in their feedback are right:
  - $t/g = 0{,}20\,\text{m/s}$ gives $10^{-1}$.
  - $v \approx t$ (g left out) gives $10^{0}$.
  - The correct option's 71 km/h is right.
  - A 2 s fall is about 20 m, so a high balcony fits.
- The model's conditions are stated everywhere: from rest, no air resistance or a vacuum, and $\Delta v = g\Delta t$ for a body not starting from rest (L2-03, L2-07, L3-05).
- Multiple choice (L1-06, L1-07, L2-08 options and reasons): exactly one option is correct each time, and every distractor's feedback names the physics correctly.
- Figures: in two-planets, A passes (5 s; 20 m/s) and B passes (5 s; 40 m/s), as the solution reads. light-gates shows the 5,0 cm body. The mid-occlusion time equals the mean speed under constant acceleration, which is right.
- L3-04: paper data are physically plausible (terminal speed about 1,5 m/s); the 5 % criterion and 0,10 s are consistent.
- Significant figures are justified by the limiting datum in every solution, and the subtraction rule in L3-03 is right.
- 360 px layout passed in the deterministic checks.
