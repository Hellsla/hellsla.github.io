VERDICT: PASS
CONTENT-HASH: 7ddb48710e22fa5c

## Blocking

## Polish
- exercises.json (L2-09): the tolerance 2 % accepts 22.03–22.93°, that is ±0.45°, while the solution states an accuracy of about 0.5°. A 0.01 reading error at one point passes (22.1° or 22.9°); opposite errors at both points (21.7° or 23.3°) do not. Either 2.5 % or "noin 0,4°" would match better.

## Checked
- Scope: the diff only: three check lines in solutions.md, and the exercises.json change, which the packet does not show; read from git it is three tolerances (L2-04, L2-07, L2-09), no task text.
- L1-04: 34.733°; 1.52 · sin 34.73° = 0.8660 = sin 60.0°. The check is now exact; with 34.7° it gave 0.8653.
- L2-06: 35.168°; 1.33 · sin 35.17° = 0.7661 = sin 50.0°; the student's 37.6° gives 0.811.
- L3-05: 19.47 mm; "paksuuden" is right, since 26.0 mm is the layers' total thickness and 26.0 mm · tan 55.0° = 37.1 mm.
- L2-04: tolerance 2.5 % accepts 1.494–1.570, so a 1° error in the angle of incidence passes (1.509–1.554).
- L2-07: tolerance 8 % accepts 0.0349–0.0409: 0.038 and the one-figure 0.04 pass, the full range 0.0758 does not.
- answers.py runs and agrees with every numeric key. Hash the same at the start and the end.
