VERDICT: PASS
CONTENT-HASH: e8f47ce86b9251be

## Blocking

## Polish
- lesson.md:186 — the example times ten periods with a hand stopwatch (8,00 s) and gives k to three figures "kuten aika 8,00 s"; the inquiry's `mittaus`, `epavarmuus` and `putoamiskiihtyvyys` say hand timing is uncertain by about 0,2 s and round g to two figures for that reason. With ±0,2 s, k would be 23,5–26,0 N/m. The answer follows the house convention on given data, so this is not an error — let a photogate or motion sensor ("liikeanturi") do the timing, and keep all numbers.
- lessons/FY5/fy5-9/lesson-answers.py:38 — the comment says 2,0216 s for 20°; the period is 2,0215 s (the lesson's 2,021 s is right) — correct the comment.
- inquiry.json:419 — child and father are compared by "yhtä pitkillä ketjuilla", but the pendulum's length runs to the centre of mass, as the theory defines it — add that the swing is modelled as a mathematical pendulum of the same length.

## Checked
- All numbers of the lesson, inquiry and mistakes recomputed with own formulas and an own RK4 integration: all agree (24,67 N/m; 2,004 s; 9,83 m/s² with 9,64–10,03; 73,76 kg; 61,69 N/m).
- Large-angle table: ratios 1,0019, 1,0077, 1,0313, 1,0732; conditions (small swings, no friction) stated where the formulas are used.
- Derivations: circular-motion shadow, vertical spring, small-angle force mg·s/l; no ω or rad/s.
- Causality: amplitude independence, mass cancelling in the pendulum, damping into internal energy.
- Simulation run in Chromium (preview's sim.js identical to source): measured T, v_max and E match the experiments; x(t) matches the cosine to 0,01 mm; energy drift under 0,01 %.
- Simulation arrows mid-motion: F and a towards equilibrium, F touches the block, v in the direction of motion; the pendulum's a includes the normal part.
- Experiments: each setup isolates its varied parameter and simState gives the measured keys.
- Force diagram of the pendulum: S = G cos α, components and the angle to scale; velocity zero; components dashed; v and a never drawn as forces.
- Figures: energy graph (0,10 J; 0,025 J at 5 cm), kuvaaja-k (T = 0,40 s), oscillation picture at x = A, 0, −A.
- Choices and exit ticket: exactly one correct option each, feedback right; hash the same at start and end.
