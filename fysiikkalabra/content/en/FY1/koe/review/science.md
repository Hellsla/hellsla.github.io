VERDICT: PASS
CONTENT-HASH: 34221b9358bcd6e0

Mode: full review of the English translation (task 88.4b, round 1) against the approved Finnish exam (fi science PASS 23c2983a3073bdec).

## Blocking
None.

## Polish
- fy1-k4: "swing" is defined in the statement as a full back-and-forth motion, so the physics is right; the glossary-style word "period" could be added once ("the period $T$, the duration of one swing").
- fy1-k5 a, rubric `reasonableness` detail "The density lies between the densities of metals" reads a little oddly in English; "is in the range of metal densities" says what the solution means. Language only.

## Checked
- Structure: a script walked fi and en tasks.json key by key: same sections, choose rules, max 70 p, part kinds, points, criteria keys and points, `correct` indices, answers, units and tolerances, and every number in every string (decimal comma vs point normalised). No difference.
- solutions.md: 429 non-empty lines in both; the numbers agree line by line. Differences: only SVG text coordinates and word order. Figure labels and aria-labels are in English with decimal points; no Finnish left in the figures.
- Own recomputation (independent formulas): k1 f 16.8 -> 17 km/h; j 0.80, 2.7, 2.0, 7.9 g/cm^3 -> A, C, B, D; i v = 4.9 m/s for both; d units (1/s, 1/(m^2 s), s/m, m/s); e 4.5e-8 m. k2 k = -0.118 cm/min, t = 110 min. k3 t = 642.9 s, s = 2057 m, from Aaro's start 343 s; extremes 1.80 and 2.35 km; relative 6 % vs 14 % (13 % from the half-spread). k4 mean 14.22 s, T = 1.422 s, dT = 0.03 s, 16.8/1.422 = 11.8 swings. k5 7.68, 7.11, 8.35 g/cm^3; brass 8.5 outside. k6 g = 9.675 m/s^2, 1.4 % below 9.81; 11.6 m/s = 41.8 km/h -> 42 (42.4 with 9.81, same rounding); three times the largest measured speed. k7 102 um, +-2 um, 784 kg/m^3 -> 780. All match answers.py output and the text.
- Physics wording in English: fundamental interactions, SI base quantities, extrapolation, gross/systematic/random error, air resistance mechanism (grows with speed, filter approaches a constant speed), density below water because of air between the fibres. Guardrails: no definition, model condition or causal claim changed in translation; every option and distractor keeps its truth value; rubric criteria ask only what the tasks give.
- Hash 34221b9358bcd6e0 at start and end.
