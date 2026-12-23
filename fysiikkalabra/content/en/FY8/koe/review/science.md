VERDICT: PASS
CONTENT-HASH: 22b63c29408db03e

## Blocking
None.

## Polish
- k6 d, Hyväksytään myös: $30\,\text{mm}$ is right only as a value computed from the student's own $\mu$; as a plate it gives $1.17\,\text{mSv}$. Optionally add "kun se seuraa omasta $\mu$:n arvosta". The key ($29.5$–$33.3$) also takes $29.5$–$29.9$; in whole millimetres the two agree.
- fy8-k5 b: the levels are those of a hydrogen atom, while ordinary cold hydrogen gas is molecular. "Cold atomic hydrogen gas" would be exact.

## Checked
- Delta (B 538) from bbf0ace453c1fda1; earlier checks stand. The k6 d "Hyväksytään myös" line now accepts $30\text{–}33\,\text{mm}$ only when it follows from the own $\mu$. That matches part c's accepted $\mu$ ($0.1137 \pm 5\,\%$ gives $29.9$–$33.1\,\text{mm}$, recomputed). The model answer (about $32\,\text{mm}$) is unchanged. The earlier k6 d polish item is resolved.
- **Delta (B 536) from b2b13b9ecb30b69c; earlier checks stand.** Recomputed from the table: $\mu = 0.1137\,\text{mm}^{-1}$, $d = 31.4\,\text{mm}$.
  - k6 d, $30$–$33\,\text{mm}$: this is the spread that part c's accepted $\mu$ ($0.1137 \pm 5\,\%$) gives, $29.9$–$33.1\,\text{mm}$. With the best-fit $\mu$ the yearly dose is $1.17\,\text{mSv}$ at $30\,\text{mm}$ (over the limit), $0.94$ at $32$ and $0.84$ at $33$.
  - k6 d equation detail: $(\dot{H}_0/9)e^{-\mu d}$ and the solved $d$ are right and match the solution.
  - k7 e: the task now asks for the assumption that the rubric scores (1 p).
  - k6 source note: the decree 1034/2018, 14 § (read on Finlex) sets $1\,\text{mSv}$ a year for the public and comparable workers.
  - Hash bbf0ace453c1fda1 at start and end.
  - fy8-k3-graph alt text: "number of pulses counted" is right; the counter counts pulses, not decays.
- Full independent review. The hash was b2b13b9ecb30b69c at the start and at the end.
- One script with my own formulas recomputed the numbers of k1–k7 from the task data; all agree with the solutions and answers.py. The k2 extreme lines came from a slope scan: $h = 6.18$–$7.37 \cdot 10^{-34}\,\text{J}\,\text{s}$.
- Previous blocking item (k6 d, row 4) is fixed: $e^{\mu d} = (\dot{H}_0/9)/\dot{H}$ follows from row 3 and leads to row 5.
- k6 d: $d = 31.4\,\text{mm}$. The annual dose is $1.05\,\text{mSv}$ at $31\,\text{mm}$ and $0.94\,\text{mSv}$ at $32\,\text{mm}$, so rounding up is right. The task criteria and k6 e agree with $32\,\text{mm}$.
- k5 b: the new Answer (exact match, smallest $10.2\,\text{eV}$) is right and agrees with the Principle and the criteria.
- k1: exactly one correct option in each item; the distractor explanations and their numbers are right.
- Rubric points add up in every part; totals are 20, 15, 15, 15, 15, 20 and 20 p.
- Definitions, models and their conditions, causality, scope, units, significant figures and accepted methods were judged. Invented data is marked as an example.
- Figures: the three SVGs in solutions.md were rendered without LaTeX typesetting. Points, error bars, lines and readings match the data. fy8-k1-stop was judged from figures.py.
- Not checked: the built English page.
