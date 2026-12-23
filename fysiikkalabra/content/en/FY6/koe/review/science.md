VERDICT: PASS
CONTENT-HASH: e4870d9399e9f68c

## Blocking
None.

## Polish
- Minor, k7 d: "a short circuit releases it in an instant": at about 330 kW, 10 kWh takes about 2 min. Better: "releases it at a very high power".
- Minor, k7 d Reasonableness: "upper limit" holds for the nominal 51.2 V; at full charge (58 V) the current would be larger. Say so.
- Minor, k3 d Also accepted: "variation of the current and the consumption of power", but the criterion accepts either: "or".
- Minor, k5 a: the criteria calculation and units_precision have the same detail.
- Minor, k7 e: "battery bank" in two criteria, "battery pack" elsewhere.

## Checked
- FULL review of this language: read every task, rubric and solution and the figure labels (figures.json). The wording carries the same physics as the Finnish text; numbers, points, correct options and criterion keys were also compared by script.
- answers.py and figures.py are the same files as for Finnish and were read there.
- Not seen: this language's figures as rendered (no captures); only the Finnish captures were looked at, all correct.
- Recomputed from the task data with my own script; every value agrees. k2: 18.0 ohm, 8.9 and 20 ohm, 0.19 A, 2.6 V. k3: 200 ohm, 13.6 mA, 13.55 +/- 0.84 mA, 136 and 73.5 mW, 40 and 80 %, 11.8-17.6 and 13.2-14.1 mA. k4: 1.375e6 V/m, 2.20e-13 N, 40.2 km/s, 1.10e19 1/s, 0.207 kg, 1936 W. k5: 2.115 C, 4.76 J, 3.82 J, 255 s, 3.33 and 7.5 mA, 411 and 542 s. k6: 2.24 mN, slope 5.62e-6, 25.0 nC, deviation 12 % (plausible for conducting spheres). k7: 10.24 kWh, 7.58 kWh, 97.7 A, 114 W, 6400 A, 391 A, 610 W, 76 W; exact 467 A, 874 W, 109 W.
- k1 a-j: exactly one correct option each; the justifications are right. Rubrics: k2-k5 15 p, k6-k7 20 p.
- practice.py check: OK. Content hash the same at the start and at the end.
