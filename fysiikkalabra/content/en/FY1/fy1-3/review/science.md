VERDICT: PASS
CONTENT-HASH: aa3f807170bf54c6

## Blocking
(none)

## Polish
- assets/sims/fy1/fy1-3/sim.js:71 — at n = 40 the simulation's readout shows the difference as -0.000 s while the table shows 0.000 s — drop the sign of a value that rounds to zero.
- assets/sims/fy1/fy1-3/sim.js:176 — the long axis ticks stand at 1.4, 1.8, 2.2 … s but the numbers at 1.6, 2.0, 2.4 … s (positions are right) — start the long ticks at 1.6 s.
- inquiry.json:178, 490, 562 — "cancel each other" — write "partly cancel each other", as the theory does.

## Checked
- batch delta review: only `"decimals": 3` on experiment 1's `vir` column changed. Run in the built page (n = 1, 5, 10, 40): the column shows −0.220, 0.076, 0.067 and 0.000 s, the same precision as the simulation's readout; raw value at n = 40 is −0.0005 s. Means 2.18, 2.48, 2.47, 2.40 s and half-ranges 0, 0.25, 0.25, 0.26 s. The question's one correct option and all feedback (−0.22 s at n = 1, under 0.01 s at n = 40, half-range about 0.25 s) still agree with the table. The earlier remark on over-fine figures is settled. Hash the same at the start and the end.
