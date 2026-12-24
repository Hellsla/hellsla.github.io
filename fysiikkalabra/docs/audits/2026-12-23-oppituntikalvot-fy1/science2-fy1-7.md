VERDICT: FAIL

# Science review 2: slide deck fy1-7 (with the new figures)

The physics, the formulas and every number are correct. The one must-fix is a label that hides two data lines in the `graph` figure (slides 4 and 5).

## Must fix
1. **`verrannollisuus` (slide 4) and `pysahdy-kolme` (slide 5), figure `graph`.** The white box of the label "ΔV = 10 cm³" covers part of the iron line (about V = 7–9 cm³) and of the aluminium line (about 18–22 cm³). Both lines look broken, and the slide's point is that they are straight lines through the origin.
   Fix: use the chapter figure's short labels, `\Delta V` and `\Delta m`, without values. A 50-wide `\Delta V` centred at (295, 296) lies between the triangle and the aluminium line and touches neither; check it in the render.

## Polish
2. **`yksikot` (slide 7), figure `units`.** "1000 ·" floats beside the large cube with nothing after the dot, so it can be read as 1000 · 1 dm³. Replace it with the whole equation, `1000 \cdot 1\,\text{cm}^3 = 1\,\text{dm}^3`, centred above both. The 1 cm³ cube is also drawn as a flat square; give it a small top and side (depth 5).
3. **`pysahdy-kolme` (slide 5), figure `graph`.** The question is about tripling, but the triangle shows a doubling (10 → 20 cm³), and the lines end at 24 cm³, before the tripled value of 10. Better: a variant without the triangle, with V ticks 5, 10, 15, 20 and the iron points (5; 39) and (15; 118) marked. The present ticks 5, 10, 20, 30 are also unevenly spaced.
4. **`virhekasitys` (slide 15), figure `two-sizes`.** The front side doubles (90 → 180) but the depth stays 30, so the large piece is a slab, not an enlarged cube. The text says only "rautapala", so nothing is false. Use depth 60 for the large one.
5. **`esim1` and `ratk1` (slides 13–14), figure `bar`.** "a = 4,0 cm" stands above the long top edge and is not tied to the side it measures. Put it to the right of the end face's vertical edge, or add a dimension line there.
6. **`siirtyma` (slide 10).** The 0,5 ml is not introduced; in the chapter it is an example. Write: "Jos kummankin lukeman epävarmuus on $0{,}5\,\text{ml}$, erotuksen epävarmuus on pahimmassa tapauksessa $0{,}5\,\text{ml} + 0{,}5\,\text{ml} = 1{,}0\,\text{ml}$."
7. **`sormenjalki` (slide 8), figure `densities`.** The figure has no unit of its own; add "tiheys (kg/m³)" above the bars. It writes "1 000", "2 700" and "7 870" where the text beside it has 1000, 2700 and 7870; use the text's form. Pine is not a pure substance, and only the notes say its value varies: label the bar "mänty (noin)".
8. **`astia` and `pysahdy-astia` (slides 11–12), figure `container`.** The origin has no 0. Add it, so that students see the intercept 45 g is read from an axis that starts at zero.

## Checked
- All 15 slides were read as images, against the figure code and the chapter text.
- Recomputed: V = 1,92·10⁻³ m³; m = 15,11 kg → 15 kg (two significant figures); iron/pine = 15,7 → "noin 16"; cubes of 10 cm³: 5,0 g, 27 g, 78,7 → 79 g.
- `graph`: the lines end at 24; 64,8 and 188,9 g at 24 cm³, so the slopes are 1,00; 2,70 and 7,87 g/cm³. Triangle: 10 cm³ and 78,7 g.
- `container`: intercept 45 g, slope 1,00 g/cm³.
- `densities`: bar lengths are proportional to the values (pine is 8 units against an exact 7,8). All values equal the chapter's table.
- `units`: the cubes' edges are 1 : 10, which is right for 1 cm³ and 1 dm³.
- `displacement`: levels at the 40 and 70 ml marks, difference 30 ml = 30 cm³. The stone is too small for 30 ml, but the figure now says "periaatekuva".
- `cubes` and `cubes-mass`: three equal cubes; slide 2 no longer gives the materials away. `bar` says it is not to scale. `m-rho-v` is correct.
- Unit conversions, the forms of the formula, the container model, floating ice and the misconception are correct and agree with the chapter.
- No label is cut off, and the only overlap is finding 1.

## Delta re-check

**FAIL**: one label is now cut off, caused by the fix to finding 5. Everything else is fixed. This section replaces the verdict above for the current deck.

**Must fix**
- **`ratk1` (slide 14), figure `bar`.** The label "a = 4,0 cm" is cut at the right edge and reads "a = 4,0 c" with half an m. In this narrower column the label is drawn larger relative to the figure, so it needs about 195–200 units but starts at x = 428 of 600. Slide 13 shows the same figure whole.
  Fix: shorten the bar by 40 units (front face 20–320, end face 320–380, dimension line 20–320, L label and "ei mittakaavassa" centred at 170) and start the a label at x = 388. This is an estimate from the render: check slides 13 and 14 again.

**Fixed**
- 1 `graph`: ΔV and Δm have no values, and all three lines are whole.
- 2 `units`: full equation, and the small cube has its top and side; the edges are still 1 : 10.
- 3 `graph3`: iron points at (5; 39,35) and (15; 118,05), on the line; the ratio is 3.
- 4 `two-sizes`: every edge doubles, depth included.
- 5 `bar`: the label is beside the vertical edge (right on slide 13, cut on slide 14).
- 6 `siirtyma`: the 0,5 ml is introduced, and the text fits.
- 7 `densities`: unit, number form and "mänty (noin)" are in. Bars are still proportional (pine 8 units against an exact 6,7: the minimum width, negligible).
- 8 `container`: 0 is on the vertical axis.

Looked at again: slides 4, 5, 7, 8 and 10–15. The figures of slides 1–3, 6 and 9 were not part of the findings and were not viewed again.

## Final verdict

**PASS**. This replaces the FAIL verdicts above. Slides 13 and 14 were checked in the new renders: "a = 4,0 cm" is whole on both and stands beside the vertical edge it measures, L = 1,20 m matches its dimension line, and nothing overlaps. No findings are open.
