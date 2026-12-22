VERDICT: PASS
CONTENT-HASH: c1a734a08c7e883c

## Blocking
None.

## Polish
- exercises.json fy3-14-L3-04: the tolerance change has no effect. templates/virhe.js judgeNumber accepts max(2 %, task tolerance, half a unit), so 331 (measurement 1 of part a) is still marked correct for part c (run with flJudge). To reject it, change the measurement data, not the tolerance: e.g. measurement 1 final temperature 8.4 °C gives about 327 kJ/kg (shown as "close", not correct); update solution and answers.py in all three languages. 373, the real forgot-the-ice error, is already rejected.
- solutions.md fy3-14-L3-03 Formula: the sentences naming the heat terms follow the finished derivation; move them before the first aligned block.

## Checked
- Delta: tolerance 0.005; effective acceptance unchanged (335, 340 accepted; 373 rejected), so no student is newly rejected.
- L3-04 solution gives 331, 373 and 335 consistently.
- Captures not opened.
