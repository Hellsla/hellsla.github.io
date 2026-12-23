VERDICT: FAIL
CONTENT-HASH: 7a0433c8ed2ddaf4

## Blocking
1. lessons/FY7/koe/figures.py `sine()` + content/en/FY7/koe/figures.json (same leak in the Finnish source): the description of fy7-k4-sin states both readings that k4 a asks for, so a screen-reader user gets that criterion free.
NYT: "The voltage is sinusoidal, its peak value is 17.5 volts and its period 25 milliseconds. The figure shows two periods, from the moment zero to 50 milliseconds."
UUSI: "The voltage is sinusoidal. It starts from zero, reaches 17.5 V at 6.25 ms, is zero at 12.5 ms, reaches −17.5 V at 18.75 ms and is zero again at 25 ms. It continues in the same way to 50 ms."

## Polish
- tasks.json k7 a names the model in an advanced task (guideline: do not). NYT: "Fit to the points a straight line according to Wien's displacement law." -> UUSI: "Present the data so that a straight line can be fitted to them, and fit it."
- tasks.json k6 b: NYT: "Determine the number of turns on the $20\,\text{kV}$ side and the current." -> UUSI: "Determine the number of turns and the current on the $20\,\text{kV}$ side." That current is already found in a, so 2 of 4 p partly repeat a.
- k6 closely repeats Sovella fy7-s3 (20 kV against 110 kV, ratio 5.5, losses 30 times smaller); a student who practised has seen it. Change the voltages or the decision asked.
- solutions.md k2 "Hyväksytään myös": NYT: nothing on extreme lines through the origin -> UUSI: "In part c, extreme lines through the origin (r² ∝ U) give about (1.76 ± 0.02)·10¹¹ C/kg; accept this."
- k3 has no figure; a small sketch of rails, rod and field would spare the student decoding "horizontal rails" in the plane of the paper.

## Checked
Read in full from the packet: exam guidelines, tasks.json (k1 a–j with options, k2–k7 all parts and rubrics), all of solutions.md, answers.py, figures.py; figures.json. Viewed the four figures at 360 px (no horizontal scroll); the rest of the page was not viewed. Computed with own code: k1 d, g, i; k2 squares, fit, both extreme lines, b, c; k3 a, c, d; k4 a–c; k5 a–c and uncertainties; k6 a–c; k7 b–e; all agree. k1 a–c, e, f, h, j checked by reasoning. Points and selection sum to 70/120. Old reports not read.
