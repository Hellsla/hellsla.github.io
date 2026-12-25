VERDICT: PASS

## Blocking
None.

## Polish
1. **fy1-6-L3-04, both values (correct the number, keep the text).** 37.9135 and 163.758 come from the ball's measured speed 3.93 m/s. The hint says "mallin nopeudesta", and the solution uses v = gt = 3.924 m/s. With the model speed the values are 1.49/3.924 = **37.9715** % and 2.434/1.49 = **163.356** %. No practical effect: the 3 % tolerance covers both.
2. **fy1-5-L3-03, 60.** The head start is 1.5 · 40 = 60 m, so the hint is true. The time from the walker's departure to the meeting is also 60 (s). A student who types that time is told it is the head start. The advice (the walker keeps going) still points forward; may stay.
3. **fy1-5-L2-03, 1.515.** The 2 % tolerance (1.485–1.545) also catches a bare 1.5, i.e. the starting position with the walk ignored. "Kerroit nopeuden minuuteilla" is then the wrong diagnosis, but its instruction (check the unit of time) does no harm; may stay.
4. **fy1-8-L1-10, 0.0686.** Uses 343 m/s; the table value in the solution is 343.4 m/s, which gives 0.06868. Rounding only, inside the tolerance.

## Checked
- All 103 values in the packet recomputed from the current task numbers with my own formulas (`/tmp/claude-0/s/814291260099/scratchpad/sci_vihje.py`). 100 agree within 1e-5 relative; the other three are items 1 and 4.
- Tables read from exercises.json: fy1-2-L3-05, fy1-4-L2-07 (least-squares slopes), fy1-5-L3-04, fy1-5-L3-05, fy1-6-L2-07 (gate 2: 4.505/0.575), fy1-6-L3-04, fy1-6-L3-05, fy1-7-L2-06. Densities 2.70 and 8.96 g/cm³ from the fy1-7 table, iron 7.87 g/cm³ from its figure.
- Figure readings from the figure source (code, not rendered images): pendulum-dots 12.2–12.9 s, line-read 2.5 m/s, two-planets 4 and 8 m/s², cylinders-read 40 → 50 ml.
- No hint value's tolerance interval overlaps the correct answer's, including the wide ones (fy1-3-L1-03 15 %, fy1-3-L3-01 30 %, fy1-8-L2-01 21 %). The matching rule was read in `templates/inquiry.js` (relative tolerance around the mistake value).
- The signs of fy1-3-L3-01, fy1-4-L1-04 and fy1-4-L3-01 match the described error.
- Values, answers and texts in the packet equal the `mistakes` in exercises.json in fi, en and fi-easy.
- Physics and direction of every hint read in the three languages: the named error matches the calculation, the guidance is right, no hint states the answer, and each fits the current task text.
- Not checked: hints in a browser.
