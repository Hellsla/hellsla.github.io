VERDICT: PASS
CONTENT-HASH: 75216fa60774bd23

## Blocking
None.

## Polish
- fy1-k5 b (solution): the rubric now also accepts copper, but the model answer only says that telling it apart "depends on the accuracy of the measurement (part c)". Could add: copper, 8.96, is clearly above the upper limit 8.35 g/cm^3.
- fy1-k4 d (solution): the Find line omits the new third question (how the error could be noticed); the model answer does answer it.
- fy1-k5 d (rubric): the "other justified way" clause stands only in the third criterion, though it is meant for any of the three.

## Checked
- Delta review: the changes since the PASS at a79838e031b1d401, recomputed from the task data by script.
- k3 a: the added request (mark the intersection, say what it means) now matches the rubric point and the solution; 642.9 s = 10.7 min, 2057 m.
- k4 b (new wording, 82341cc00b): students 1–5 are the five results of the Given line; mean 14.22 s, half of the range 0.3 s, T = 1.42 ± 0.03 s. It no longer gives away part a. k4 d: the third rubric point is now asked for.
- k5 b: aluminium 2.70 is far below the lower limit 7.11 g/cm^3. Accepting copper with an uncertainty argument is right: 8.96 is above 8.35.
- k5 c: 96/13.5 = 7.111 and 96/11.5 = 8.348 g/cm^3, so 8.3 is the correct rounding. Accepting 8.4 (from 8.35) is fair and changes no conclusion: brass, 8.5, stays just outside.
- k6 b: the least-squares line through the origin gives 9.709, so 9.71 m/s^2 is right and is now named correctly; the reading 9.675 is 1.4 % below 9.81. k6 d: 42 km/h.
- k7 a: noticing an outlier is now asked for, as the rubric and the solution (several N, graph) expect. k7 c, d: 102 ± 2 µm, 784 kg/m^3.
- Translation: numbers of tasks.json and solutions.md compared line by line with the Finnish by script, no difference; the changed sentences say the same physics. The three English-only wording fixes (k4 c "falls to a tenth of its previous value", k5 d "relative uncertainty caused by", origin line) are correct.
- practice.py check: OK. Hash 75216fa60774bd23 at the start and the end.
