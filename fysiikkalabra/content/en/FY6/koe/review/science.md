VERDICT: PASS
CONTENT-HASH: fba83b8dd91c400c

Mode: full review of the English translation (task 88.4e, round 1) against the approved Finnish exam (fi science PASS b1a896e1400b409c).

## Blocking
None.

## Polish
- fy6-k3 b, Formula (as in the Finnish): $p$, $n$ and $r$ in $\Delta U = p \cdot U_R + n \cdot r$ are not named. "$p$ the percentage error, $n$ the number of digits, $r$ the resolution" would do.
- fy6-k7 c, Formula: $R_\text{k}$ is the resistance of the cable (Finnish "kaapeli"); an English reader cannot infer the subscript. Name it once. In k1 c the same symbol $R_\text{k}$ means the total resistance.
- fy6-k5 d, conclusion detail: "exceeding which as the voltage of the dynamo varies could damage the capacitor" is hard to read.

## Checked
- **Delta (B 536) from a8cd92824eb0a28b; earlier checks stand.** Only fy6-k7 d changed: a short circuit "can release a large part of" the $10\,\text{kWh}$ as an arc and heat. This is right: a short need not empty the pack, and "can" is kept. It agrees with the $6.4\,\text{kA}$ of the same part. No number changed. Hash fba83b8dd91c400c at start and end.
- Script, fi against en tasks.json: same keys, sections, choose rules, points, criteria, `correct` indices, answers, units and tolerances; every number in every string agrees. No difference.
- solutions.md: 379 non-empty lines in both; numbers, relation signs, $\Delta$, $\pm$ and roots agree line by line. The two model figures have identical geometry; their labels and aria-labels are in English with decimal points.
- Read side by side: every option, statement, criterion and solution step. Directions (field, force on the lower sphere, first grid positive), comparisons (dims/brightens, smaller/greater, below the line), $F_\text{A}$ and $F_\text{B}$, terminal and source voltage, resolution and error limit, and "at most" conditions keep their meaning. k1 a–j have exactly one correct option each.
- Own recomputation: k1 e 2.5, j 9.13, 7.61, 9.35, 13.5 A; k2 17.99, 8.93, 20 ohm, 188.6 mA, 2.6 V; k3 200 ohm, 13.6 mA, 13.5 ± 0.8 mA, 136 and 74 mW, 12–18 and 13.2–14.1 mA; k4 1.375e6 V/m, 2.20e-13 N, 40.2 km/s, 1.10e19 1/s, 0.207 kg, 1936 W both ways; k5 2.1 C, 4.76 and 3.82 J, 255 s, 3.3 and 7.5 mA, 411 and 542 s; k6 2.24 mN, 25.0 nC, 12 % shortfall, uncertainties 7, 5 and 4 %; k7 10.24 and 7.58 kWh, 97.7 A, 114 W, 6.4 kA, 391 A, 610 and 76 W, exact 100 A and 467 A. All agree with answers.py and the text.
- Hash a8cd92824eb0a28b at start and end.
