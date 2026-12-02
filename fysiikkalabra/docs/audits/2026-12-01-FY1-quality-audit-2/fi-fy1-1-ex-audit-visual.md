# fy1-1 (fi) visual audit, exercise set

CONTENT-HASH: 52b2f576c5d9dea2 (same at start and end)

## Critical
none

## Major
none

## Minor
- [Minor] exercises, task 1-1 (capture `open-exercises-1280-1`) — the task's expand icon at the top right overlaps the end of the first line: "Yksi" runs under the button. The shared task-card header needs a right margin on the text (`templates/site.css`); this is not a per-task fix.
- [Minor] exercises.json fy1-1-L1-10, text ending `$k = d_\text{suurempi}/d_\text{pienempi}$.` — the final full stop sits right after the subscript and looks like a raised dot in capture `open-exercises-1280-8`. Fix: move the full stop outside the maths, or rewrite as `Halkaisijoiden suhde on $k = d_\text{suurempi} : d_\text{pienempi}$.`
- [Minor] exercises.json fy1-1-L3-03 — the answer chip reads `380 cm` for the 375 cm answer (two significant figures from `5,0 cm`). This is consistent with the data but reads like an arbitrary rounding next to the solution's 375. Fix: show `3,8 m` or say in the solution that 375 cm is rounded to 380 cm. For science: confirm the intended precision.
- [Minor] exercises.json L2-05 and L2-06 — the data tables are narrow, left-aligned and 270 px wide beside a 640 px column at 1280 px. Usable. Optional only; not a defect.

## Checked
open-exercises-1280-1 (level 1, solution open), open-exercises-1280-8 (L1-09 and L1-10 with hint), open-exercises-L2-1280-4 (L2-04 and L2-05 table), open-exercises-L3-1280-3 (L3-02 and L3-03); the two exercise figures were not opened (eclipse, rain-field, scale-marks: descriptions read in the packet only). Not opened: the other exercise parts, the 390 px task views.

## Notes
Each solution has the seven stages in order, with the formula set symbolically and then substituted, a boxed answer and Järkevyys as its own block. Units are upright with thin spaces, in maths, and decimals use the comma on screen (the JSON table's `0.387` renders as `0,387`). Tasks put the situation first and the question last. Instructions are clear.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
