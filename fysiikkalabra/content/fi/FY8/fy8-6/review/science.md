VERDICT: PASS
CONTENT-HASH: 28bb4735856e4975

## Blocking

## Polish
- inquiry.json `virhe`, the right option's feedback — "kaikilla LEDeillä noin 0,1 V pienempi": the data give 0,06–0,12 V — write "0,06–0,12 V pienempi".
- inquiry.json `simulaatio` `model` and the `koe-2` solution — "kuten oikeissa LEDeissä" is unconditional, while lesson.md says the difference is no general value — "kuten monissa oikeissa LEDeissä".

## Checked
- Read in full (Finnish): lesson.md (each figure as its alt text and labels, not looked at as a picture), inquiry.json, exit-ticket.json, lesson-answers.py, the five prior-knowledge lines in curriculum.json; sim.js for its model and adapter; the git diff since the passed version. This replaces my earlier report of today, written from the diff alone.
- The change: 1.602e-19 C x 1.22 V / 3.00e14 Hz = 6.5148e-34 J s, so 6,51e-34 J s and -1,7 % are right; 6,52 was a double rounding. No old value is left.
- Six-LED line: my fit gives 4.054e-15 V s, -0.050 V, h = 6.494e-34 J s (-2,0 %). The redrawn dashed line meets the axis at y = 325.5 px (my value 325.7).
- Theory: hc/e = 1240 V nm; 1,97 V (630 nm), 2,5 V (500 nm), gap ratio 1,4; 6,7e-34 from the slope 4,2e-15.
- Experiments: currents at 2,20 V 17,8 / 13,9 / 11,1 / 0,11 / 0 / 0 mA and the red I–U values recomputed from the model equation; U_k = 1,880 V. Each experiment varies one parameter and locks the other; sim.js uses the stated equation and values.
- Transfer 953,8 nm, check 2 6,675e-34 J s, exit ticket 3,06 V, and all mistake values agree.
- Every choice has exactly one right option; the distractors' feedback is right.
- Theory, misconceptions, summary, feedback and exit ticket agree: colour from the energy gap, brightness from the current, slope and not one LED.
