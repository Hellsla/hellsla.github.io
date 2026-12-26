VERDICT: PASS
CONTENT-HASH: 0dc23fcf654f8d40

## Blocking
None.

## Polish
- s2 b/d: b now gives two significant figures because the thermal power (about 2000 W) is approximate, but d gives 1790 W from the same power with three and no reason. Optionally about 1800 W (inside the tolerance).
- s1 b: an "at most" value, 1193, is rounded up to 1200 in the solution, while the task answer and the criterion say 1190. By the house rule a limit is rounded down: 1190.
- s2 b, answer: "Se on noin 83 %" now reads as referring to the answer; "Tämä massa on" would be clear.
- s3 c (carried): the "asked" line names the more uncertain point and leaves out the other cause of uncertainty.
- s3 b tick 4 detail (carried): omits the ratio of two distant points, which the tick accepts.
- fy8-s3-gm alt text (carried): names a tape measure, but the figure draws dimension lines.

## Checked
- The change against origin/main is two lines of solutions.md. s2 b: the reason for 3.5 kg now names the thermal power, from which the mass is calculated; right, and it settles the earlier polish note. s2 d: 110 W · 0.8953 = 98.48 W, which rounds to the 98 W of the answer and the criterion (98.5 had suggested 99).
- Every task, criterion and solution reread; all task data, criteria values and solution numbers compared with the Finnish version by script: they agree; the added word explanations are right.
- Recomputed from the task data with my own script: s1 2.22 and 1.97 eV, 296 nm, 1193, 1107 nm, 0.83 eV; s2 5.594 MeV, 3.52 kg, 83.3 %, 1791 W, 98.48 W, 0.566 mSv; s3 net rates, both tables, fitted d = 1.31 cm, K = 3.15e4 cm²/min, 36.2 cm, 0.23 µSv/h, 14 % and 6 %; s4 0.782 MeV, 7.16, 135 s and 270 s; s5 3.67 %, 3.49 a, 6 t, 83 000 half-lives. All agree with the solutions.
- Scope, units, stated conditions, accepted methods and common mistakes are in order; the s3 data is declared as calculated from a model.
- practice.py check: OK (84 points). Hash the same at the start and the end. Figures judged from their code and data, not from new captures.
