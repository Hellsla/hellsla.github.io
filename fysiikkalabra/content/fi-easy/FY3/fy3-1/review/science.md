VERDICT: PASS
CONTENT-HASH: bb3c144358af50f0

## Blocking

## Polish
- inquiry.json pred-1, option "jousi jäykistyy" — the feedback refutes it with "mallin arvot", but the simulation computes G = mg and assumes a linear spring, so it cannot show this option is wrong. The real reason is that the weight itself triples, and a calibrated meter reads the force whatever its spring does — say that the weight triples whatever the spring is like, and that the meter is used only where its spring stretches in proportion to the force.
- lesson.md:181 — "Kuu on paljon pienempi taivaankappale … Siksi" gives size as the cause. That is fine at this level (C), but the cause is mainly the body's mass (Jupiter is about 11 times as wide as the Earth, yet its g is only 2,5 times as large) — consider "pienempimassainen".
- lesson.md:316 scene, aria-label "Venymät on piirretty mittakaavassa" — the picture does not show the spring's unloaded length, so the 1 : 6 ratio cannot be checked from it. With a rest length of about 75 px the ratio is about 1 : 6, so it is plausible. Consider dropping "mittakaavassa" or showing the unloaded length.

## Checked
- I recomputed every number in one script and all of them agree: worked example 1177,2 N → 1,18 kN and 445 N; siirto 72,67 → 73 N (mistakes 19,44, 117,72 and 7,41); check-2 8,8 m/s² (mistakes 0,114 and 44,9); calibration 3,5 N (distractor 8,96 ≈ 9,0); the review choice 4,5 cm; the pysähdy box 9,0 cm; the exit ticket 7,5 cm; 70 kg → 690 N; 1,5 kg → 15 N; 500 g → 4,91 N; pred-1 and pred-2 98,1, 294 and 248 N; Kuu/Maa 0,165 ≈ 1/6; Mars/Maa 0,38. lesson-answers.py runs and gives the same values.
- force-extension figure: pixel scale 35,1 px/N and 44 px/cm. The points 2,5/1,0, 5,0/2,0 and 10/4,0 are on the line, and the line ends at 11 N and 4,4 cm. It is to scale.
- weight-mass figure: the lines end at 162, 371 and 981 N at 100 kg, and the Jupiter line's slope gives 24,8 m/s². It is to scale.
- sim.js: G = m·g with the table values. The stretch, the arrow and the ruler use the one scale G_FULL = 2480 N, so the pointer reads G at rest; the oscillation is only drawn and simState holds the rest values. The bars are m·g/chartFull, the readout matches, and the 1280 px capture shows 16,2, 37,1, 98,1 and 248 N.
- Experiments: exp-1 locks body and varies m; exp-2 locks m and varies body. simState gives m, g, G and body, so the initial state Maa, 10 kg is right.
- Every prediction, check and Etsi virhe item has exactly one correct option, and every distractor's feedback says correctly why it is wrong.
- The johtopäätös and check-3 model answers call the numbers model values, and they agree with the theory and the summary.
- Scope: force only as a measure of interaction, with G = mg. N = kg·m/s² is left to FY4; there are no Newton's laws.
- Definitions (voima, paino, massa, g) agree with the glossary; g is given in m/s², never N/kg.
- The hash was the same at the start and at the end.
