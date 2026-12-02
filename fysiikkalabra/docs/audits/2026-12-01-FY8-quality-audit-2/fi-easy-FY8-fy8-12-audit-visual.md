# Visual audit: fy8-12 Ionisoiva säteily ja elimistö (fi-easy), 2026-12-01

## Lesson
CONTENT-HASH: cf7b1ed5b2d296a8 (at start and end)
(The packet's captures were missing; I ran `screenshot.py fy8-12 --lang fi-easy`, captures in content/fi-easy/FY8/fy8-12/review/shots/. A first run without --lang wrote Finnish-source captures; I did not use them.)

### Blocking
- none (no Critical, no Major found)

### Findings
- [Minor] fig-3 (jaljet, lesson.md:80–89; fy8-12-fig-3-390, theory-1280-2) — labels "tiheä ionisaatio, lyhyt matka", "harva ionisaatio", "harvoja vuorovaikutuksia" sit on the tissue band edges on white patches and cover cells/band borders; the ionipari legend line is loose under the γ band. Readable but cramped. Fix: move labels into the gaps between bands or beside the bands.
- [Minor] fig-6 (vaimeneminen, lesson.md:198–249; fig-6-390, theory-1280-5) — the third lead point (≈16,5 mm, 0,125) has dashed guides but no tick label on the y-axis, so its meaning is not readable; the equation label crosses a grid line and the "alumiini" label patch cuts the blue curve. Fix: label 0,125 (or drop the third point) and keep labels off the curve.
- [Minor] fig-1 hero (fy8-12-fig-1-390, intro-1280) — shaded, glossy 3D look (gradients on table, GM tube, monitor) differs from the flat vector style of the other figures; α/β rays are tiny at 390 px. Fix only if the teacher wants style unity.
- [Minor] sim-390 / sim-1280 — the Este menu reads "lyijy" while the readout says "Este: ei estettä" (d = 0); at 390 px the Mittaa button, Lähde, Este and slider labels sit unevenly. Fix: align control rows in the shared component.
- [Minor] Selkeä suomi (NOTES §12), theory: terms used without a first-time explanation: "Heikennyslaki", "järjestysluku", "geometrinen hyötysuhde" (exercise 12-22). Fix: a short "eli …" the first time.
- [Minor] theory-1280-3 — empty gap under the paragraph beside the GM figure (about 120 px). Fits the "figure beside" rule; no fix needed beyond a taller paragraph.

### Checked
top-390 and intro-1280 (via contact sheet and intro), sim-390/-1280, fig-1…fig-6 and fig-9 (390), example-390-1/-2, stage-tutki-390-1, theory-1280-1/2/3/5, stage-exercises-390-1, stage-tarkista-390-1, contact-1/6/8. Not opened individually: stage-selita 390 parts, open-ennusta, exp-koe, theory-1280-4/6/7, open-tarkista, open-exit, most inquiry stages at 390 (covered only through contact sheets, if at all). Prose of Esimerkki, Ydinajatus and theory read in capture; Finnish reads naturally, glossary terms used consistently, no mechanical filler found. Maths typography: aligned rows, decimal comma, `\cdot`, upright units, colon division all correct in example and theory.

### Scores (dimensions 7–10)
illustrations (7) 4 · typography (8) 5 · Finnish (9) 4 · accessibility/interface (10) 4

## Exercise set
CONTENT-HASH: 6559f6723de456c3 (at start and end)

### Blocking
- none

### Findings
- [Minor] exercise 12-22 solution (open-exercises-L3-1280-8) — symbol T is used for the transmitted fraction (T = (1/2)^{d/d_{1/2}}), while T commonly means period/temperature; defined only by the formula. Fix: write "osuus T" in the Periaate, or use p. (for science: confirm notation)
- [Minor] exercise 12-25 figure (open-exercises-L3-1280-12, fig-9-390) — graph has axis quantity and unit and a 2 mm grid; the single orange dot at 800 is the only marker, the rest is a curve (fine for a task whose data are given as a model line, but not labelled "esimerkkiaineisto"). Fix: say in the description that the data are illustrative.
- [Minor] exercise 12-17 (open-exercises-L2-1280-7) — long aineisto link text and quotation marks mix ”…” and '…'; reading is hard on a phone. Fix: shorten the link label, one quote style.
- Source note: L1-05 and L3-01 Sijoitus/Järkevyys contain `$$ … $$` blocks with blank lines between each row in the source; they render correctly (aligned rows, 12-5 and 12-24 captures), so no finding, but the source is fragile.

### Checked
contact-6 and contact-8 (all exercise levels), stage-exercises-390-1, open-exercises-L2-1280-7, open-exercises-L3-1280-8/11/12, fig-9-390. Solutions seen are complete (Annettu → Kysytty → Periaate → Kaava → Muunnokset → Sijoitus → Vastaus → Järkevyys), maths aligned, fractions and units correct, decimal comma consistent. Other exercise captures were judged only at contact-sheet size.

### Scores (dimensions 7–10)
illustrations (7) 4 · typography (8) 5 · Finnish (9) 4 · accessibility/interface (10) 4
