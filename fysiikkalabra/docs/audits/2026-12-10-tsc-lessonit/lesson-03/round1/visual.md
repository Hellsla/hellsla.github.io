VERDICT: FAIL

## Blocking
- [Major] Tables `orbit-types`, `readings`, `sol-table` at 390 px: the stacked-row labels show raw LaTeX ("Height $h$", "Radius $r$", "Speed $v$", "Period $T$ (min)"), because the table's column headings are put into `data-label` and are not rendered by KaTeX. Broken notation on the phone, which is the main device. Lesson 2 has no such table, so this is new. Fix in the shared table component (render the label, or build it from the rendered header). Failing that, write these headings without LaTeX ("Height", "Radius") and give the symbol in the cells or the caption. Checked: shots/orbit-types-390.png and a fresh 390 px capture of `sol-table`.
- [Major] Figure 3 (`l03-sensors.svg`): the dashed "reflected light" arrow runs straight through its own label, so the text is struck through, and "Sun" touches a ray. Also the reflection leaves the ground at x≈276, outside the grey swath (x 360–600), so the picture implies the sensor sees light from a point it does not cover. Fix: move the label to the left of the arrow (about x 190, y 215) or give it a background; move the "Sun" label clear of the ray; move the reflection point into the swath. For science: confirm the swath geometry.

## Polish
- [Minor] `orbit-law`: inline `\dfrac` (F_g = G Mm/r², a_n = v²/r, T = 2πr/v) stretches the line spacing and strands "T = 2πr/v" at a line start. Move F_g, a_n and T to display rows (one equation per row), or use `\frac` or a slash inside the text.
- [Minor] Worked-example check and the pattern in the readings solution: the chain T² = 4π²r²/v² = 4π²r³/GM, so T²/r³ = … is set inline in prose with display fractions. Make it a display block like the other solutions.
- [Minor] Activity cards: "(" is left at the end of a line before "5 min)" and "12 min)" (Start card 3 at 1280, Investigate card 4). Join "(" and the number with a non-breaking space, or let the unit stay with the bracket.
- [Minor] `readings` table at 1280: the first column (400 km) is set in a smaller grey face than the others, so it looks like a different table.
- [Minor] Start at 1280: the objectives card is much shorter than Figure 1, leaving about 200 px of empty column to its right beside the caption and paragraph. Figure 1 is "medium" but fills 640 px. A "small" size would balance it.

## What works
- All four figures use the palette consistently, have LaTeX labels, a caption with "Source: drawn for this course" or "Drawn for this course", and alt text that says what to look at. Colour is not the only cue: orbits differ in line style, water/land in the legend. "To scale" and "not to scale" are stated (Figures 1 and 2).
- Figure 2: velocity blue and gravity orange, with overlines, as the project convention says. Figure 4: legend and pixel size are clear.
- Worked example is staged symbolically first, one equation per row, with aligned equals signs at 1280 and 390. No clipped formulas. Every number in prose carries its unit in LaTeX; no plain numbers with units found in the source.
- No people's names and no logos. Headings and tone match Lesson 2. The figure sits beside the objectives at 1280.
