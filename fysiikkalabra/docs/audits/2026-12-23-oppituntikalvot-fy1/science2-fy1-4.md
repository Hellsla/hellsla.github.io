VERDICT: PASS

# Science review 2: slide deck fy1-4 (all 16 rendered slides and their figures)

## Must fix
None. No error in the physics, the mathematics or the plotted values.

## Polish
1. **Slide 11 `pysahdy-k`, figure `two-points`.** The s axis is linear, but it is marked 3, 7, 11 and the origin has no number, so the first interval (0–3) is shorter than the others (4). Slide 3 teaches an even scale. Mark `[2, 4, 6, 8, 10, 12]` (or `[4, 8, 12]`) instead of `[3, 7, 11]`; the points then sit between grid lines, as in a real reading.
2. **Slide 12 `merkki`, title.** "Kulmakertoimella on suunta" is inexact: the coefficient has a sign, and the sign tells the direction of the line (the chapter: "Kulmakertoimen merkki kertoo suunnan"). Proposed title: "Kulmakertoimen merkki ja merkitys".
3. **Slide 5 `pysahdy`, figure `one-far`.** The line goes exactly through the five other points, so the figure already shows the fit with the far point left out, while the text says not to leave it out at once. Add to the notes: "Kuvan suora on piirretty viiden muun pisteen mukaan. Jos kaukainen piste otetaan mukaan, sovitettu suora siirtyy alemmas."
4. **Slides 9 and 10, figure `slope`.** The label b touches the line. Move it to the free space right of the point, below the line, for example `a.X(0) + 22, a.Y(1) + 26`.
5. **Slide 8 `alue`, figure `interp`.** The white box of "interpolointi" erases the edge of the t axis from 6 s to the arrowhead, and the left end of the green bracket runs over the point (1 s; 0,6 m). Drop the white box, or raise the label, and shorten the bracket's end marks.
6. **Slide 14 `ratk1`, figure `kettle-fit`.** The white box of "2,5 min" erases the t axis between about 2,6 and 4,5 min. Drop the box or raise the label. In the answer box the double underline touches "min" of the unit fraction; write the unit as `{}^\circ\text{C/min}`.
7. **Slide 12, figure `signs`, and slides 7 and 16, figure `proportion`.** The white boxes of "k < 0" and "b ≠ 0" bite into the edge of the orange line. Move both labels about 10 units down.
8. **Slide 4 `sovitus`, figure `fit`.** The black legend sample still starts right beside the point (2 s; 0,8 m) and looks like a line drawn from it (also in the first review). Start both samples further right or place the legend above the data.

## Checked
- Recomputed: slide 11 k = 2,0 m/s, and the drawn line s = 2t − 1 passes through both points. Kettle: k = 8,0 °C/min, b = 20 °C, t = 2,5 min; residuals +0,8 to −0,4 °C.
- Cart data: residuals from s = 0,5t are at most 0,2 m, three points on each side. Slide 6 (opening view only): d = 0,758 m is the root mean square for k = 0,30 m/s, b = 0.
- Figures: `slope` k = 0,5, b = 1, Δx = 6, Δy = 3; `proportion` b = 0 and b = 2; `signs` one rising and one falling line; `interp` measured range 1–6 s, the dashed part continues the same line; `curve` ends above and middle below the line; `one-far` five points on the line and one 1,4 units below. All match their slide texts.
- Axis quantities, units, points and scales are right in every figure; no label is cut off.
- Slide texts agree with lesson.md. The first review's points on slides 12 (same material), 13 (a, b) and 14 (crosses, reason for the figures) are done.
