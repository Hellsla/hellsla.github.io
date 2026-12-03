# Visual audit: fy8-13 Säteilyannos ja säteilyturvallisuus Suomessa (fi), lesson and exercises

CONTENT-HASH: d4daf68bdbf21366 (at start and end). Captures current for this hash.

## Critical
None.

## Major
None.

## Minor
Lesson
1. `fy8-13-fig-8-390` (graph "puoliintumispaksuus kuvaajana", cm axis, used by the exercise task) — the dense minor grid dominates at 390 px, only one marker (d = 0), y tick labels are small. Fix: lighter or sparser minor grid; the figure is meant to be read by the student, so keep major gridlines at 10 µSv/h and 5 cm only.
2. `fy8-13-fig-5-390` (suoja graph) — the third dashed guide (about 5 µSv/h at d = 18 mm) has no tick label while the other two guides do; the reader cannot read the value. Fix: add the tick "5" or drop the third guide.
3. `fy8-13-fig-3-390` (painotus) — the result `H_T = 20 mSv` is red. Red is the project's force colour, so it can read as a force; the colour is only emphasis. Fix: use the figure's orange or bold dark text (the project convention itself is not questioned).
4. Lesson, "Ulkona Suomessa ulkoisen taustasäteilyn annosnopeus" — "ulkona ... ulkoisen" repeats. Fix: "Suomessa ulkoisen taustasäteilyn annosnopeus on ulkona tavallisesti …".
5. Terminology: the lesson table says "terveydenhuolto", exercise 13-13 (table and text) says "Lääketieteellinen käyttö/Lääketieteellinen käyttö" and 13-17 "lääketieteellinen käyttö". Fix: use one term in both (the figure `fig-2` and the table use "terveydenhuolto").
6. Worked example, stage 5 `Sijoitus` (`fy8-13-example-390-2`) — row `= 2,4 · 0,0016667 Sv` shows seven digits, against the two-figure rule stated in stage 6. Not wrong as an intermediate value, but looks untidy. Fix: write `\frac{0{,}0020}{1{,}2}` evaluated as `0{,}0017` kept to one more figure than the answer, or leave the fraction until the last step.

Exercises
7. Tables in exercises 13-13, 13-22, 13-23 (`stage-exercises-390-2`, `open-exercises-L2-1280-9`, `open-exercises-L3-1280-5/7`) — the table is narrower than the card, the caption wraps into 2–3 short lines inside the narrow table, numbers are left aligned (4,0 / 1,1 / 0,8 not aligned on the decimal comma) and in 13-13 "Lääketieteellinen käyttö" nearly touches its value. Fix (shared component): table width 100 % with a caption outside the table, right-align numeric columns.
8. 13-23 solution (`open-exercises-L3-1280-7`) top of the check — the line `(300 + 380 + 260) : 3 ≈ 313` has no lead-in naming what it computes (which wrong mean?). Fix: add a lead-in "Pelkkä kolmen jakson keskiarvo:". Doubt for science: does this row belong to 13-22 d) as a wrong-method comparison?
9. 13-9/13-16 style solutions, `Annos` block (`open-exercises-L2-1280-9`) — `= 1944 µSv ≈ 1,9 mSv`: four digits shown before rounding, fine, but the chain mixes µSv and mSv on one row; consider showing the conversion row `= 1{,}944 mSv`.

## Checked
Contact sheets 1, 3, 5, 7; figures fig-1, fig-2, fig-3, fig-4, fig-5, fig-8 at 390; intro-1280; fig-row-1280; sim-390; sim-1280; example-390-1 and -2; stage-selita-390-3 and -6; stage-ennusta-390-1; stage-exercises-390-2; open-exercises-L3-1280-1, -5, -7; open-exercises-L2-1280-9. Not individually opened: the remaining open-exercises parts (seen only at contact-sheet size), exit-ticket, and the experiment captures; the figures `fig-6`, `fig-7` are not in the capture set, `fig-7` was seen only in the contact sheet. The deterministic checks (layout, a11y, latex) are green in the packet and not repeated.

Decimal commas in tables and text render correctly on the built page (checked: `4,0`, `1,1`, `0,8`, `2,5–20`); the source's apparent decimal points did not appear on the page. Number-with-unit is LaTeX throughout the text I read; no plain quantity found.

## Scores
Lesson: illustrations 4 · typography 4 · Finnish 4 · accessibility 4
Exercises: illustrations 4 (graph with dense grid) · typography 4 · Finnish 4 · accessibility 4 (tables narrow on phone)
