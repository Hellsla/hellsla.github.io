VERDICT: PASS
CONTENT-HASH: a0326e268a2f0f8e

Checked (fi, en, fi-easy): tiles fi-1 and the figure captures p-2, p-13 (fi 390 and 1280), p-17 (fi-easy), p-22 (en, fi-easy 1280). The supplied preview shows the figure rasters (webp) missing, so only the label overlays appear. I re-rendered all 8 figure tasks myself with site.css and the pics folder linked (fi opened in full; en and fi-easy captures re-made but only p-22/p-17 viewed). In the fi re-render the raster plus labels fit together (p-2 car/ruler, p-13 forces, p-14 circuit, p-17 ruler, p-22/p-28 graphs, p-23 points, p-24 plank); the unrendered `$...$` in my re-render was only because my crop had no KaTeX script, not a content defect. Read the JSON text of p-6, 7, 8, 10, 11, 18, 19, 21, 26, 28 and scanned all three files for plain-number units and decimal separators: no plain numbers with units; decimal comma in fi and fi-easy prose and solutions; en uses points.

## Blocking
None.

## Polish
- p-22 (all languages), figure fy3-3/extrapolation-points: the axis label "θ (°C)" is clipped at the right edge at 390 and 1280 px in the preview (also p-23, p-28 "t (s)"). Probably the preview lacking the site's SVG overflow handling; the real library must show the whole label.
- All numeric tasks (fi, fi-easy): the preview prints "Oikea vastaus: 47.5 kPa" with a decimal point, while the solution has 47,5 kPa. The bank page must format the shown answer with the decimal comma in fi and fi-easy.
- p-19 (fi, fi-easy, en): the unit is typeset as `\text{J/(kg} \cdot \text{K)}`, with the parenthesis split between `\text` groups. Write `\text{J/(kg}\cdot\text{K)}` as `\mathrm{J/(kg\cdot K)}` or `\text{J}/(\text{kg}\cdot\text{K})`. The same applies to the answer unit field "J/(kg·K)", which uses a middle dot instead of `\cdot`.
- p-8 (fi): `\bar{x}` where the house notation uses `\overline`; check against NOTES.md §1.
- p-2 (fi, en, fi-easy): the labels "muutettava: s / mitattava: t / vakiona: ..." in the figure sit in a text block, not in the glossary's phrasing "muutettava muuttuja"; consider the same terms as in the question for consistency.
