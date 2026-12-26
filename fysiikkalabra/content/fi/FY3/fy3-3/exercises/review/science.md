VERDICT: PASS
CONTENT-HASH: 7057ee2a44cd6bd9

## Blocking
None.

## Polish
- exercises/solutions.md:294 (fy3-3-L2-08) — the stated reading accuracy of 2 kPa and the accepted 7 % do not match exactly at one end: a last point read as 100,5 kPa gives 98,0 °C, just outside 85–97 °C. The task and figure place the point visibly above the 100 kPa line, so ordinary readings (101–104,5 kPa) are accepted. — No change needed; a wider tolerance would accept the wrong model again.

## Checked
- Delta review: L2-03, L2-08 and L3-04 with their tasks, solutions and answers.py lines; other tasks not re-read.
- Previous Blocking finding (L2-08) is corrected: the tolerance 0,07 accepts 84,5–97,3 °C and leaves out 97,6 °C, the result of pressure proportional to the Celsius temperature with the point at 102,5 kPa.
- L2-08 recomputed: k = 0,275 kPa/°C, θ = 90,9 °C; readings 101–104,5 kPa give 96,2–84,7 °C, all accepted.
- L2-08: exercises.json, the solution (7 %, 85–97 °C) and the answers.py comment say the same.
- L2-03 recomputed: 75 − 27,5 = 47,5 kPa; the reading accuracy of 2 kPa justifies two figures and agrees with L2-08.
- L3-04 recomputed: 37,0 − 36,4 = 0,60 K; the wording 'kuinka paljon pienempi' agrees with the sign of θ_suu − θ_otsa.
- The figure gives every point the tasks need and does not give the answers away.
- Hash the same at the start and the end.
