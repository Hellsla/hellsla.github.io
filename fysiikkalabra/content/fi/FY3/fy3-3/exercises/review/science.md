VERDICT: FAIL
CONTENT-HASH: d68cc8f41a8eca5c

## Blocking
- exercises/exercises.json:352 and solutions.md:293 (fy3-3-L2-08) — A (assessment correctness): the tolerance 0,08 accepts 83,6–98,2 °C. The wrong model of this lesson, pressure proportional to the Celsius temperature, gives 100 °C · 100/102,5 = 97,6 °C and is now marked correct. The comment in answers.py line 32 still says that the tolerance is 0,05 and leaves out 97,6 °C, so the set also contradicts itself. — Use a tolerance that leaves out 97,6 °C. 0,07 (84,5–97,3 °C) does, and still accepts every reading of the last point from 101 to 104,5 kPa. Write the same percentage and range in the solution ('7 % … 85–97 °C') and in the answers.py comment.

## Polish
None.

## Checked
- Delta review: L2-03, L2-08 and L3-04, read with their tasks, solutions and answers.py; other tasks not re-read.
- L2-08: k = 0,275 kPa/°C, θ = 90,9 °C; a reading error of 2 kPa in the last point gives 84,7–98,0 °C.
- L2-03: 75 − 27,5 = 47,5 kPa; a reading error of 2 kPa moves the result by 2 kPa, so 48 kPa with two figures and the tolerance 8 % are right.
- L3-04: means 36,4 °C (forehead) and 37,0 °C (mouth), difference 0,60 K; the new wording 'kuinka paljon pienempi' agrees with the sign of θ_suu − θ_otsa.
- Hash the same at the start and the end.
