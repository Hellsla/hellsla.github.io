VERDICT: PASS

# Second science review: slide deck fy1-2 (all 16 rendered slides, new figures included)

## Must fix
None. No wrong value, label, unit or proportion was found.

## Polish
1. **pysahdy-mm (slide 6), `metre()`**: the figure is on screen from the start (`"f": false`) and shows "2,5 m = 2500 mm", so it gives the answer before the students have thought about the question. Change the figure's label to `2{,}5\,\text{m} = \text{?}\,\text{mm}` (and the aria-label to "Viivain, jonka pituus on 2,5 m."), or remove `"f": false` from the figure so that it appears after the question. Do this one first.
2. **muunnos (slide 7), `ladder()`**: "·1000" beside the arrow km → m does not say what is multiplied, and can be read as "km · 1000 = m". Add a caption under the stairs: "lukuarvo kerrotaan".
3. **mittakaavat (slide 15), `scales()`**: "Maa / 1 km = 10³ m" and "atomi / 1 nm = 10⁻⁹ m" can be read as the sizes of the Earth and an atom. Add as the first line of the right column: "Taulukossa on kullekin mittakaavalle sopiva yksikkö, ei kohteen kokoa."
4. **mittakaavat (slide 15), `scales()`**: the micro prefix is italic (`\mu\text{m}`), but slide 3 says units are upright, and slide 5 has an upright µ. Use `1\,\text{µm} = 10^{-6}\,\text{m}`. In the last row write `1\,\text{valovuosi} \approx 9{,}46\cdot10^{15}\,\text{m}` (the "1" is missing).
5. **nelio (slide 8), `square()`**: the figure (1 m² = 100 dm²) is right but uses another unit pair than the text (km² → m²), with nothing linking them. Add to the text: "Sama kuvassa: $1\,\text{m}^2 = 10\,\text{dm}\cdot10\,\text{dm} = 100\,\text{dm}^2$."
6. **herate (slide 2), `voyager_rulers()`**: the only Sun–object figure without "ei mittakaavassa". Add that caption below the rulers (the figure needs about 40 units more height).
7. **suure (slide 3), `quantity()`**: the "12" touches the ruler's right edge. Widen the ruler, for example `f.rect(40, 106, 535, 72, …)`.

## Checked
- Recomputed: 30,1 AU = 4,50296·10⁹ km (4,503; 4,50); t = 1,50199·10⁴ s (1,502·10⁴) = 4,172 h (4,17); 1 AU: 499,0 s = 8,317 min (8,32); light-year 9,461·10¹⁵ m; 1,85 · 0,92 = 1,702 → 1,7 m².
- `quantity`: pencil 0–12,0 cm at 40 units per cm, millimetre ticks right. `metre`: 25 divisions of 0,1 m, 1 m at 0,4 and 2 m at 0,8 of the length. `square`: 10 × 10 squares. `ladder`: 1000, 100, 10. `prefixes`: all seven. `si`: all three.
- `digits`: 0,00340 has three significant digits, the right boxes are green. `cancel`: right. `neptune`, `moon`, `light`: values match the text, "ei mittakaavassa" is shown. `voyager-rulers`: three rulers of equal length, 4, 10 and 40 divisions.
- Simulation, opening view only (not run): Voyager 2 2,17·10¹⁰ km = 145 AU = 20,1 h; Sun 401 px at 3470 km per px.
- The first review's points on slides 4, 11 and 14 are corrected; its slide 15 point remains (item 3).
- Slide texts and notes against the chapter: no contradictions. No cut-off or overlapping labels except item 7.
