VERDICT: PASS
CONTENT-HASH: 9dd02a75ec73ac73

## Blocking

## Polish
- inquiry.json:7 — the goal "selittämään heijastuneen valon polarisaation avulla … miten näytöt ja 3D-lasit toimivat" ties displays and 3D glasses to reflected light; they work with polarising films (the theory says so) — attach "reflected light" to the sunglasses only.
- inquiry.json:402 — "kallistaa eli kääntää päätään sivulle 90°": turning the head sideways (looking to the side) does not rotate the lenses' transmission axes, tilting does — gloss it as "kallistaa päätään olkapäätä kohti".
- assets/sims/fy7/fy7-15/sim.js:19 — with two polarisers the readout "angle between the transmission axes" is |θ3 − θ1|, so θ3 = 180° reads 180° although the axes coincide (cos² is right) — show min(d, 180° − d).
- lessons/FY7/fy7-15/lesson-answers.py:39 — the comment says the slope is "≈ 359 lx"; the code gives 360,7 lx — correct the comment.

## Checked
- Delta review: the only change is in lesson.md:166, where the sentence "Näin käy myös veden ja märän asfaltin pinnassa" moved from the middle to the end of the paragraph.
- In its new place the sentence refers to partial polarisation along the surface and to mostly horizontal glare; both are true for water and wet asphalt.
- The causal order is now unbroken: the component along the surface reflects more strongly, so the reflected light is partially polarised along the surface, so glare from a horizontal surface is mostly horizontal.
- Glass is still the example of an insulator, and water and wet asphalt are still not called non-conductors.
- The paragraph agrees with the next one (Brewster's angle, metals), the summary (lesson.md:371), meta.json's Brewster card and the glossary.
- No number, formula or symbol changed, so nothing was recomputed and the simulation was not run again; the earlier results are carried by the previous PASS.
- The four polish items were checked against the current files and are still open.
