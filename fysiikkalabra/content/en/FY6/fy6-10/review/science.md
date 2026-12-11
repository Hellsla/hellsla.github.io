VERDICT: PASS
CONTENT-HASH: 05d32ea9d59a0d69

## Blocking
- none

## Polish
- content/en/FY6/fy6-10/inquiry.json:257 (koe-2 conclusion `model`): still open from the earlier reports, and outside this delta. The model answer describes only the field lines for opposite charges, and "ended at the negative charge" holds for every line only when $\lvert q_2\rvert = \lvert q_1\rvert$. Fix: add one clause for same-sign charges, or the condition.

## Checked
- Delta review: ennuste-1 gains one `figure` per option (opt-half, opt-quarter, opt-same, opt-slight) and `"layout": "figures"`. No option text, feedback, correct flag or number changed.
- Recomputed with $F = kq_1q_2/r^2$, $k = 8.988\cdot10^9$, $q = 20\,\text{nC}$: 3.0 cm gives 3.99 mN, 6.0 cm gives 0.999 mN, 12 cm gives 0.250 mN, and the ratio is exactly 1/4. The feedback numbers match.
- The figures (`lessons/FY6/fy6-10/figures.py` `_opt_dist`) are to scale as their alt text says. The centre distances are 100 px for 3.0 cm and 200 px for 6.0 cm. The arrows are 0.50, 0.25, 1.0 and 0.90 of the reference length L, so each picture shows its own option and only that option.
- Force diagram: both spheres are positive, and each carries one force arrow pointing away from the other sphere (repulsion). The two arrows are equal (a third-law pair, each on its own body). Force is in the force colour, the reference arrows are grey, the labels are $\overline{F}_0$ and $\overline{F}$ with overlines, and no velocity or acceleration is drawn.
- Exactly one option is correct (the quarter), and its figure is the only one with 0.25 L arrows. Every distractor's figure matches the wrong claim its option makes.
- Screenshot fig-3 at 390 px checked: it shows the reference row and the 6.0 cm row as described.
- Hash 05d32ea9d59a0d69 (`--lang en`) was the same at the start and at the end.
