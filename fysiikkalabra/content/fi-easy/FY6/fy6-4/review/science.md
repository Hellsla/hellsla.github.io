VERDICT: PASS
CONTENT-HASH: 20909a0cc3734ea0

## Blocking
None.

## Polish
- inquiry.json:112 (with assets/sims/fy6/fy6-4/sim.js, `kk`) — above a total current of 0.6 A all dot speeds are scaled down together, so in parallel the dots of branch 1 slow down when R2 is made smaller although I1 is unchanged; the readings stay right and the suggested experiment values (at most 0.18 A) are not affected — add one sentence to the howto: compare speeds within one picture, read sizes from the meters.

## Checked
- lesson, inquiry and exit ticket read in full; same physics and numbers as the fi version; hash the same at the start and the end.
- Recomputed with my own formulas: worked example 0.10 A / 0.033 A, transfer 0.30 A, voltage division 5.4 V, find-the-error 12 ohm, exit ticket 115 / 40 ohm. All agree.
- Lamp and 20 ohm in series at 5.0 V: I = 0.178 A, 1.44 V + 3.56 V, as in the figure.
- Ideal battery and wires without resistance are stated where the constant branch current is used.
- Simulation: series 40.0 mA, 4.00 / 2.00 V and parallel 120 mA, 50.0 ohm match the options and the fi captures; both experiments change only R2.
- Figures of this language at 390 px viewed: circuits, polarities, current directions, scales and numbers right.
- Not done: the simulation was judged from its code and the captures, not run in a browser.
