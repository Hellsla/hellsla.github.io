VERDICT: PASS
CONTENT-HASH: d3fc9adc02d29689

## Blocking
None.

## Polish
- k2 d, Principle: "is perpendicular to both the velocity and the field, when the velocity is perpendicular to the field" attaches the condition to the wrong claim. The magnetic force is always perpendicular to both; $\overline{v} \perp \overline{B}$ is what makes the path a circle. Same in the Finnish.
- k7 d, Reasonableness: skin at $33\,{}^\circ\text{C}$ is called "an object at room temperature". Same in the Finnish.
- k6 c, Substitution: $S$ is in €, then divided as €/a (also in the Finnish).
- k4 c and k6 b: the data field `unit` is still the Finnish "kierrosta". An exam page has no answer field, so by the code no student sees it.

- k7, also accepted (note on the source): the English now says the slope of the $(1/\lambda_\text{max}, T)$ graph is $b$, which is right, since $T = b \cdot 1/\lambda_\text{max}$. The Finnish source still says $1/b$, which is an error to correct there.

## Checked
- The files changed during the review. The packet was made for 407c5938f9e02425; I diffed the packet's copies against the current files, and that slope is the only change. My first pass had missed the error. The report covers the current version.
- tasks.json against the Finnish exam: same ids, points, option counts, correct indices, answers, tolerances and numbers. Numbers in solutions.md agree line by line except that slope.
- Recomputed in my own script; agrees with answers.py and the solutions:
  - k1: d 0.08 V; i 73.7°.
  - k2: fit 1.74e11 C/kg, graph 1.72e11; extreme lines 1.68e11 to 1.85e11, so ±0.084e11.
  - k3: 0.30 V, 0.50 A, 0.060 N, 0.15 W = I²R.
  - k4: 40 Hz, 12.37 V, 0.0516 T, 2788 turns, 3.72 A.
  - k5: 3.327, 3.347, 3.321 µm; ±27, 12, 6 nm; k = 6.
  - k6: 1.728 MW (14.4 %), 57.1 kW (0.48 %); 500 turns; 334 175 €/a, 8.98 a (9.67 a with transformer losses).
  - k7: b = 2.758e-3 m K, 4.8 % low; 9.47 µm; 5269 K.
- Part 1: one correct option per item; distractors stay wrong in English.
- Lenz directions, thin-film phase change and emissivity shift are right. Scope is within FY7; rubrics match the tasks.
- Model graphs have the Finnish coordinates. Figures were checked from source, not on a rendered page.
