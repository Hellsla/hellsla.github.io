VERDICT: PASS

# Science review: slide deck fy1-4

## Blocking
None.

## Polish
- Slide 14 (`kettle-fit`): the rings A (0 min; 20 °C) and B (5,0 min; 60 °C) also enclose the measured points 20,8 °C and 59,6 °C, so it looks as if k is read from data points, against slides 10 and 16. The numbers are right. Mark A and B with small crosses on the line, or add to the notes that they are points of the line, not the measurements.
- Slide 4 (`fit`): the legend's black sample starts right beside the point (2 s; 0,8 m) and can be read as a horizontal line drawn from it. Move the legend away from the data.
- Slides 13–14: the solution is split into a) and b), but the example has no such parts. Letter the two questions or drop the letters.
- Slide 14: the result has two significant figures without the chapter's reason (the points are read from the line to two figures). Add it to the notes.
- Slide 12: "Massa-tilavuuskuvaaja: kulmakerroin on tiheys" holds for pieces of one material. The chapter's theory has the same short form; "saman aineen" would make it exact.

## Checked
- Recomputed: slide 11 k = 8,0 m / 4,0 s = 2,0 m/s. Kettle k = 8,0 °C/min, b = 20 °C, t = 2,5 min. Residuals from the line are +0,8; −0,1; +0,5; −0,2; +0,4; −0,4 °C, so "enintään noin yhden asteen" holds; three points lie on each side. The least-squares line (7,85 °C/min; 20,5 °C) gives 2,48 min, which agrees.
- Cart data: residuals from s = 0,5 m/s · t are ±0,1 and −0,2 m, three points on each side; the least-squares slope is 0,48 m/s.
- Figures, from the code and the screenshots: axes, units, points and lines are to scale. In `slope`, k = 0,5, b = 1, Δx = 6, Δy = 3. In `proportion`, b = 2 and b = 0. In `signs`, the slopes are +0,77 and −0,69. In `interp`, the measured range is 1–6 s and the dashed part continues the same line. In `curve`, the residuals are +1,2; −0,1; −0,9; −0,9; −0,6; +0,4; +1,7, as the text says.
- Slide 6 (opening view only, simulation not run): d = 0,758 m is right for k = 0,30 m/s, b = 0 as the root mean square the chapter defines.
- Formulas for k, b and x, the unit rule, the two meanings of Δ, interpolation and extrapolation, the outlier advice and direct proportionality agree with the chapter.
- The kettle is the chapter's worked example and slide 11 its Pysähdy question. Neither is a chapter exercise, and the cart data differ from the exercises' cart tables.
