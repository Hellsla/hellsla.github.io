VERDICT: PASS
CONTENT-HASH: 85610711292229c2

## Blocking

## Polish
- lesson.md:362 — M(CuSO4) = 159.61 g/mol is given without its own sum, although the house rule asks for the formula with coefficients and the substitution — add M(Cu) + M(S) + 4 · M(O) (the value is right).
- lessons/KE1/ke1-7/lesson-answers.py:3 — Cu and S are missing, so the CuSO4·5H2O value is not computed by the script — add both and the hydrate.
- lessons/KE1/ke1-7/lesson-answers.py:7, 9 — the comments show rounded molar masses (342,30 and 74,10), against the rule that a molar mass is not rounded — write 342,296 and 74,096.
- inquiry.json:99 — "The size of the sample" can also be read as its mass, which does affect the number — write "volume", as the feedback does.

## Checked
- All molar masses recomputed with my own formulas: sucrose, Ca(OH)2, CuSO4·5H2O, H2O, NaCl, NH3, Al(OH)3.
- Worked example, transfer task, check-2, home investigation, the rice task and the listed common-mistake values recomputed: all agree.
- Significant figures: molar masses unrounded, final answers follow the data.
- Mole, Avogadro constant, atomic mass and molar mass, O and O2, formula unit: agree with the guardrails, no misconception reinforced.
- Figure source and labels: Al 22 and Fe 11 dots, the Ca(OH)2 bar to scale, 1 mol masses. Captures not opened.
- sim.js (read, not run): n = m/M, N = n·N_A, 10^22 particles per dot; the model box says the same.
- exp-1 and exp-2 vary only the left substance; the initial right scale (iron, table salt) is as decided.
- Choice items: exactly one correct option each, distractors wrong, feedback correct; exit ticket and model answers agree with the theory.
- Scope: amount of substance is in the KE1 contents; concentration is left to ke1-8.
- Open: the atomic masses were not compared with the MAOL table (not in the repository); the home investigation's safety sentence awaits the teacher's approval, which this PASS does not give.
