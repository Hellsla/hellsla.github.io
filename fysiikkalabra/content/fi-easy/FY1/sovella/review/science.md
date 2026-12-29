VERDICT: PASS
CONTENT-HASH: 738caaef6c3e55dd

## Blocking
None.

## Polish
- fy1-s1 b: "Hyväksytään myös" accepts a slope from a software fit, but the shared graph_read tick asks for two points read from the line (as before, not changed here).

## Checked
- Delta review of the two changed sentences in solutions.md, fy1-s1 (part b "reading the graph" and the third common mistake). Read: the diff, the packet's scope and check results, the whole of task fy1-s1 (text, table, parts, criteria), its solution b-d and common mistakes, answers.py and the fy1-s1 data in figures.py. fy1-s2 and fy1-s3 were not re-read, and no page or capture was viewed.
- Recomputed from the task table with my own least-squares fit: t from 0.4 s gives 0.79983 m/s and constant term -0.161 m; t from 0.6 s gives 0.79925 m/s and -0.160 m; all points give 0.756 m/s, so "too small" is right.
- Changed sentence 1: the fitted line passes 0.319 m at 0.6 s and 1.439 m at 2.0 s; the measurements there are 0.3209 m and 1.4396 m. The read points (0.32 m, 1.44 m) are on the line to reading precision and the measurements are within 2 mm of it, so "almost the same places" is true. The old wording, that they are not measurement points, could mislead. The figure's points and its label (1.12 m / 1.4 s = 0.80 m/s) agree.
- Changed sentence 2: 0.7998 m/s is the four-digit slope of the fit from 0.4 s, the interval that part b, part c and the figure use (0.7993 belongs to the fit from 0.6 s). It agrees with 0.800 m/s in part c and with fy1-s1-fit-04 in answers.py.
- Also agree: largest deviation from the line 1.9 mm (text: about 2 mm), 7.8 m at 10 s, extrapolation 8 s = 5 x 1.6 s.
- The change says the same in fi, en and fi-easy. Hash the same at the start and the end.
- Second delta (only its diff was read): the part b sentence now says that the values are taken from the line, not from the table, although the measurement points are at almost the same places. This is correct: the line gives 0.319 m and 1.439 m, the table 0.3209 m and 1.4396 m. No number changed, and the meaning agrees with the unchanged English sentence.
