VERDICT: PASS
CONTENT-HASH: 63bbcdac556a018a

## Blocking
None.

## Polish
Carried from round 5, none Blocking:
- s10 b still names the method ("area of the (t, v) graph") and s10 a names the rows; s7 a, s8 a, s9 a signal the method. "How far does the car travel ... Justify your method" would match the intro's "decide yourself".
- The intro does not say the ten tasks are a pool to choose from; teacher.md already sequences them across the 90 minutes, so one short sentence would match.
- unit.md "The big picture": "where needed to fitting a model" is ungrammatical; write "where needed, fitting a model and interpreting it".
- Variety: s3, s6, s7, s8, s9 are all slope-from-linearised-graph; a different target in s9 would widen it.
- The recognition chart is very tall (viewBox 380 x 1868); the visual reviewer owns the phone check.

## Checked
- Round 6, full mode, hash matches the packet. Only change since the round 5 PASS (c183fe06e): git diff c183fe06e..HEAD in en touches inquiry.json, sovella/tasks.json and sovella/solutions.md, layout only.
- s9 model answer and criterion detail: T^2 = 4.04 s^2/m * 1.50 m - 0.003 s^2 = 6.06 s^2, T = 2.5 s; same numbers, signs and units; the criterion detail keeps the "approx" form without the -0.003 term as before. Now an aligned block, then "so T ...".
- s10 model answer: 15.0 m/s - 2.99 m/s^2 * 6 s = -2.9 m/s; unchanged. s10 criterion detail: s = 15.0*2.0 + 1/2*15.0*5.0 = 30.0 + 37.5 = 67.5 m; unchanged.
- Työ pinta-alasta, Reasonableness: 1/2 * 75 N/m * (0.120 m)^2 - 1/2 * 75 N/m * (0.040 m)^2 = 37.5 * 0.0128 = 0.48 J; the factor is distributed over the bracket, value and unit unchanged and equal to the area result 0.48 J. Rest of the solution unchanged.
- Kirjoita koevastaus model: s = 1/2 a t^2 = 1/2 * 2.0 m/s^2 * (6.0 s)^2 = 36 m; unchanged, now three aligned rows (the closing full stop after the display is gone, harmless).
- No wording, criteria, task demands or numbers changed; the round 5 judgement of s1 to s10 (authentic contexts, rising demand, shared criteria, real common mistakes, seven-step solutions, 90-minute workload) stands. practice.py check is OK.
