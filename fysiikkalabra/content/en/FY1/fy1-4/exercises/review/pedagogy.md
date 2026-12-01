VERDICT: PASS
CONTENT-HASH: 06f2c3168cb27c3c

## Blocking
- none

## Polish
- exercises.json L3-05: the steeper line (through (1.0 s; 0.55 m) and (6.0 s; 3.45 m)) has only one data point clearly below it (5.0 s; 2.60 m). The others lie on or above it, so "points on both sides of each line" holds only barely. Lower the end point a little, for example (6.0 s; 3.40 m), if the answer 16 % allows it.

## Checked
- L2-02: new data table with its own points (not the earlier figure points). The task now says to fit the line through the middle and that it need not hit the points. Least-squares gives 0.794 t + 0.52 and 6.87 m. The solution reads (1.0 s; 1.3 m) and (6.0 s; 5.3 m), k = 0.80 m/s, 6.9 m. Tolerance 6.5 to 7.3 m is fair for an eye fit, and the reasonableness check agrees.
- L2-02: the solution explains the principle (random scatter, line through the middle, extrapolation is only an estimate) before the formula, and can be followed step by step.
- L3-05: the "find the student's error" part is replaced by a constructive task: fit your own line, then use the steeper and gentler lines as bounds. The arithmetic is correct: 0.58 and 0.42 m/s, mean 0.50, half range 0.080, 16 %. The comparison of your own slope with the range is explained in the solution.
- L3-05: the final question (what the estimate does not guarantee) is answered in the solution. The "error" kind is correctly changed to "model".
- L2-09: the task now says to fit a line by eye on the 6 to 12 h points and read two points far apart. Marking points without joining them matches the glossary definition of kuvaaja. The solution is consistent (7.3 and 16.4 gives 1.52 °C/h, 10.3 and 22.5 °C checked). The answer 1.5 °C/h is unchanged.
- The model answer a) no longer allows a joining curve, consistent with the lesson.
- L1-0x reasonableness wording "error" to "uncertainty" is terminology only.
- answers.py is consistent with the solutions and tolerances.
- Hash at the start and at the end: 06f2c3168cb27c3c (en).
