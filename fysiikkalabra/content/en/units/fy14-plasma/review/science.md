VERDICT: PASS
CONTENT-HASH: 591f9a65f25c12c9

## Blocking
None.

## Polish
1. `lessons/units/fy14-plasma/figures.py` (`ionisation`, right box): the electron at (577, 158) is now 19 units from its proton, the same distance as the bound electrons in the gas box (19). Its arrow shows that it moves away, so the picture is not wrong, but a clearer one moves the third proton left, for example from x = 560 to x = 545, and keeps the electron at x = 577.

## Checked
Delta review of the changed figures only (commit 81d865dcc against b3e991052) and the aria-label and text beside them; the rest of the unit was not judged again. The picture was looked at as a file, not on the built page, so the placement of the labels on it was not checked.

Figure `ionisation` (inline SVG rendered and looked at; coordinates read). Six protons and six electrons, so the box is neutral as the label says. All six electron arrows lie inside the box and none points at a proton; the closest (from (540, 195)) passes beside its proton. The arrows point in six different directions, which fits "move separately in all directions". The protons have no arrows: a fair simplification, since they are much slower. The gas and ionisation boxes did not change. The aria-label and the text beside the figure still match.
