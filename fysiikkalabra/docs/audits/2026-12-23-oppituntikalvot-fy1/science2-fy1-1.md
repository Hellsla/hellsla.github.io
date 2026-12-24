VERDICT: FAIL

# Science review 2: slide deck fy1-1 (new figures)

All formulas, numbers and answers are correct. Two figures draw objects at false relative sizes without saying so, in the chapter whose subject is size.

## Must fix

1. **Slide 4 `kymmenpotenssi`, figure `kalvo/powers` (type B).** The proton is a circle and the Planck length a dot about 9 times smaller; the real ratio is about 10²⁰. Nothing on the slide says that the drawing is not to scale. Add a last line to the figure: **"ei mittakaavassa"** (muted, as in `atom`; the canvas needs about 40 units more height), and end the alt text with **"Ei mittakaavassa."**
2. **Slide 14 `kohteet`, figure `kalvo/objects` (type B).** The icons grow down the list as if they showed the sizes, but the neutron star is drawn at 0.6 times the Earth (really about 1/650) and the Sun at 1.2 times (really about 110). The chapter's own figure says "kuvakkeet eivät ole mittakaavassa"; the slide version dropped it. Add below the last row: **"kuvakkeet eivät ole mittakaavassa"**, and the same to the alt text.

## Polish

3. **Slide 11 `ratk1`, figure `kalvo/atom`.** The "e" of "ei mittakaavassa" lies on the atom's outline (slide 10, the same figure, is clear). Move the label away from the circle, for example below "protoni" at the bottom right.
4. **Slide 8 `aine`.** "Atomit liittyvät molekyyleiksi" sounds as if all atoms do. The chapter says "voivat": **"Atomit voivat liittyä molekyyleiksi."** The chapter's figure also says "ei mittakaavassa"; here only the alt text does. Add **"ei mittakaavassa"** to the figure.
5. **Slide 12 `valovuosi`, figure `kalvo/lightyear`.** The arrow has no label, and Earth and star are about the same size. Label the arrow **"valo"** and add **"ei mittakaavassa"**.
6. **Slide 16 `gravitaatio`.** The electromagnetic comparison holds for charged particles: **"Kahden varatun hiukkasen välillä sähkömagneettinen vuorovaikutus on gravitaatiota valtavasti voimakkaampi."** (The chapter has the same short wording.) The question is about planets but the figure shows the Sun and the Earth: **"Miksi gravitaatio silti hallitsee planeettojen ja tähtien välillä?"**
7. **Slide 11 `ratk1`, heading b.** More exact: **"b) Suuruusluokkien ero on eksponenttien erotus"**. It works on the exponents of the orders of magnitude, not on those of any two numbers in standard form.
8. **Slide 2 `herate`.** The proton's 1,7·10⁻¹⁵ m is a diameter, as on slide 10: **"Protonin halkaisija on noin …"**
9. **Slide 15 `vuorovaikutukset`, figure `kalvo/forces`.** The dashed orbit runs through the label F̄; move the label below the arrow. "e⁻" almost touches the panel's right edge.
10. **Slide 5 `suuruusluokka`, figure `kalvo/axis`.** The top dot (10²⁷) hides most of the axis arrowhead; extend the axis upwards by about 20 units.
11. **Slide 1 `otsikko`, figure `kalvo/title`.** The orange arrow after the Earth is cut off at the right edge. Crop the first row just after the Earth (inner viewBox width about 754 instead of 762), or show the whole arrow.
12. **Slide 13 `osoite`, alt text.** The alt text says "Aurinkokunta", the box "planeettojen alue": use **"planeettojen alue"** in the alt text.

## Checked

- All 16 rendered slides read as images, with the notes, figure code and alt texts, against the chapter text.
- Recomputed: k = 6.47·10⁴ → 6.5·10⁴; exponent difference 5; 1 ly = 9.46·10¹⁵ m; 4 ly = 3.78·10¹⁶ → 3.8·10¹⁶ m; 4.2·10⁵ → 10⁶.
- Slide 5: the axis positions are linear in the exponent. Slide 6: the point is at lg(4.2·10⁵) = 5.623, correctly nearer 10⁶.
- Slide 9: atom 200 m gives a nucleus of 2–20 mm (pea); nuclear mass share in hydrogen 99.95 %.
- Slides 13 and 14: planets' region 9·10¹² m, Earth–Moon orbit 7.7·10⁸ m, Local Group about 10²³ m, Virgo supercluster about 10²⁴ m, Milky Way 9.5·10²⁰ m, event horizon 2.5·10¹⁰ m, Orion Nebula 2.3·10¹⁷ m: all agree.
- Slides 15 and 16: force directions are right, the force pairs are equal and opposite, and beta-minus decay has the right products.
- Slide 7: the person and the ball match the 10 m scale bar.

# Delta re-check

**VERDICT: PASS** (replaces the FAIL above; commit d0893786, renders of 06:48 UTC)

- Must fix 1 and 2: fixed. Slide 4 says "ei mittakaavassa" and slide 14 "kuvakkeet eivät ole mittakaavassa", both also in the alt texts.
- Polish 3–12: all fixed (slides 1, 2, 5, 8, 11, 12, 13, 15 and 16).
- The changes broke nothing: no label is cut off or overlaps another, the axis positions and all numbers are unchanged, and the new title and question of slide 16 match the figure and the answer.
- Optional, not a condition: on slide 15 the foot of the letter F̄ is close to the dashed orbit but does not touch it, and on slide 11 "ei mittakaavassa" is close to "vetyatomi".
- Checked: the diff of `kalvot.json` and `kalvot_figures.py`, and the new renders of slides 1, 2, 4, 5, 8 and 10–16. The deck and figure code of slides 3, 6, 7 and 9 did not change.
