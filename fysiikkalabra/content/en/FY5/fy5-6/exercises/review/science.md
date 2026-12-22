VERDICT: PASS
CONTENT-HASH: f8e8bf8137addd64

## Blocking

## Polish
- content/en/FY5/fy5-6/exercises/solutions.md:109 — L3-02 (unchanged text): the shown speeds give $7672.17 - 7671.03 = 1.14$, but 1.13 is printed (unrounded 1.1332) — show three decimals, 7672.166 and 7671.033.
- content/en/FY5/fy5-6/exercises/solutions.md:25 — L1-03: the row $m\tfrac{v^2}{r}$ is not used, and the last row does not follow from it without $a_\text{n} = v^2/r$ — write $\gamma\tfrac{Mm}{r^2} = m a_\text{n}$ instead, as in the Principle.

## Checked
- The earlier blocking item is fixed: L1-12 now says "two hundred quintillion newtons", which is $2\cdot10^{20}$ N.
- L1-12 recomputed: $1.981\cdot10^{20}$ N; distractors $1.98\cdot10^{18}$, $1.98\cdot10^{22}$ and $7.21\cdot10^{23}$ N; extremes $1.89\ldots2.05\cdot10^{20}$ N; check $mv^2/r = 1.99\cdot10^{20}$ N. One option is correct and every feedback names the right error.
- All 23 numeric answers and L1-09 (with its three distractors) recomputed with own formulas from the task data: all agree with exercises.json, solutions.md and answers.py.
- Formula blocks read on disk (the packet's diff shows them run together): separate aligned rows, correct algebra.
- L2-07: 7.67 km/s at an altitude of 400 km is right (7.671).
- L2-09: $T^2/a^3$ is −2.46 % for Neptune and spreads 0.35 % over the five planets. Calling the deviation a mismatch of the table values, not a failure of the law, is right.
- L3-04: the three ratios differ by 1.2 %, planet d by a factor of 4.01, $T_\text{d} = 15.7$ d; c and e alone give $1.59\cdot10^{30}$ kg.
- Figure fy5-6/radat: the English labels and description give all four distances, the shapes are to scale, and no answer is given away.
- Hash the same at the start and the end.
