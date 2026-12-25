VERDICT: PASS
CONTENT-HASH: c672de8f4a6ef049

## Blocking

## Polish
- inquiry.json:340 (hook) — "lähes poikittain" with 3 A holds only very near the needle (60 µT at 1 cm against the horizontal part of Earth's field, about 15 µT in Finland); the text says only "aivan neulan yläpuolella" — give the distance, for example "noin 1 cm:n päässä".

## Checked
- Every lesson and inquiry number I recomputed agrees with lesson-answers.py; the coil values come from my own numerical sum of current loops, not from the closed formula.
- Koe 1: 4,67 / 2,46 / 1,66 / 1,25 mT; Koe 2: 2,46 / 2,41 / 1,25 / 0,36 mT at x = 0 / 5 / 10 / 12 cm; each setup locks everything but the varied parameter.
- Long-coil formula: 93 / 98 / 99,5 % at l = 10 / 20 / 40 cm; conditions (long, air inside, far from the ends) stated at the formula.
- Measurement: own least-squares fit gives k = 2,465 and 0,012 mT/A, B0 = 0,035 mT; µ0 = 1,23 · 10⁻⁶ Vs/(Am), 1,7 %; the finite-length factor 0,983 explains the gap (1,25 · 10⁻⁶).
- Worked example, Etsi virhe, transfer and check 2 with the values in their mistake feedback; symbolic first, rounding justified.
- Right-hand rule in both Pysähdy tasks, the exit ticket, wire-field, coil-field, coil-dims, electromagnet and the four compass options: all consistent.
- Choices: exactly one correct each, distractors wrong, feedback physics right; the end-of-coil option curves match their texts.
- wire-graph and coil-fit figures: plotted points match the stated values.
- sim.js (read, with captures at load and Koe 2): implements the stated on-axis model; front strands down gives N on the right; radius, no iron, no Earth's field and schematic lines are said.
- Iron core by domain alignment, soft iron against permanent magnet: mechanism right and the same in theory, summary and check 3.
