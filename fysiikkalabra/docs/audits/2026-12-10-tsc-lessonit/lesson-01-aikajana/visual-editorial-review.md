VERDICT: PASS

## Blocking
(none)

## Polish
- [Minor] sim.js alt/caption texts are literals in the script; project rule puts sim texts in lang/fi.json under sims.<name>. The file comment says the texts are English only (the TSC page is English), so accepted here; name the exception in the sim spec.
- [Minor] Interface labels "Käyttöohje", "Mallin oletukset", "Laskennan selitys" are Finnish on the English page (shared template, not this sim). For the shared-template owner.
- [Minor] iss.webp is used twice (1998 and 2000); the 1998 text says the photo shows 2011, which is honest, but the 2000 row does not say so. Add "(2011)" to its credit line (already in it) or a short sentence like the 1998 one.
- [Minor] Hubble drawing: panels are pale grey rectangles with low opacity, less distinct than the Apollo drawings; give them the same white as the body strokes or a navy outline.
- [Minor] Panel role="region" x7 adds landmark noise for screen readers; the aria-labelledby is correct, but a plain div would do.

## Checked
- All 8 captures opened: closed-390/1280, open-apollo11, open-artemis, open-mars at 390 and 1280. Palette navy #012169 and pink #fca5c7 match; dots, line, +/- and open-row tint are consistent; the line passes through the dots at both widths; no clipping or overflow; text is large and readable.
- Layout: 390 stacks image, credit, text; 1280 puts image left and text right with the credit under the image; no empty gap. Sticky bar overlap ignored as stated.
- Images rendered and viewed: apollo-11, apollo-17, hubble (SVG, drawn, simple and coherent, labelled "Drawing made for this course, not a photo"), iss.webp, perseverance.webp, artemis-launch.webp (sharp, uncluttered, alt texts accurate).
- Credit lines are complete (author, date, source, "Cropped/Resized", NASA notice). The Perseverance photo for Ingenuity is disclosed in the text. Photo dates are consistent with the lesson text.
- Editorial: the English is plain, correct and consistent. The calc block is correct LaTeX with `\text{years}`. Mid-word breaks (un-til, heli-copter, gener-ally) fall at syllable boundaries.

## Scores
illustrations 4 · typography 5 · Finnish n/a (English text; fine) · accessibility 4
