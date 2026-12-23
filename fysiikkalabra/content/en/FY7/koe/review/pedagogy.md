VERDICT: PASS
CONTENT-HASH: d7b16ca9d83de4c1

## Blocking
None. The earlier finding is fixed: the fy7-k4-sin description (figures.py and figures.json) now gives zeros and extremes instead of stating the peak value and period as answers.

## Polish
- tasks.json k7 a: "Fit to the points a straight line according to Wien's displacement law." names the model -> "Present the data so that a straight line can be fitted to them, and fit it."
- tasks.json k6 b: "Determine the number of turns on the $20\,\text{kV}$ side and the current." -> "Determine the number of turns and the current on the $20\,\text{kV}$ side." The current is already found in a.
- k6 closely repeats Sovella fy7-s3.
- solutions.md k2 "Hyväksytään myös": accept extreme lines through the origin, about (1.76 ± 0.02)·10¹¹ C/kg.

## Checked
Full read (earlier round) + delta f60eb315eb..HEAD: k1 c and e justifications, k2 b reasonableness (6.6 cm agrees with the data), k3 task text (now unambiguous without a sketch), k5 d principle, k7 graph label move (viewed in the built page), k4 figure description (read in the built page).
