# Visual audit: fi FY8 fy8-2 (lesson and exercises), hash 581116e16614012c, round 1

No Critical findings. Everything else is below.

## Critical
(none)

## Major
- [Major, exercises] fy8-2-L2-08 (Spektri A–D option figures; `open-exercises-L2-1280-8`). Evidence: in the two-column option grid the tick numbers (`400 … 700`) and the axis title `λ (nm)` render at about 8–9 px. The answer rests on reading line positions (413, 496, 653 nm) from this scale. Proposed fix: stack the options in one column, or enlarge the tick type in the `pick-*` figures. I could not see this task at 390 px because there is no capture of it, so the phone case is unverified. Please capture it.

## Minor
- [Minor, lesson] lesson.md `### Energiatilat selittävät viivat`, paragraph "Absorptio on käänteinen tapahtuma…" (`theory-1280-2`). It is a single block of about 140 words (the lint warns above 130) and holds three ideas: absorption and re-emission, cold gas versus the Sun, and the closing sentence. Fix: split it at "Kylmässä kaasussa…" without removing any reasoning. Move "Elektronin energiatilat ovat kvantittuneet, ja spektrit ovat siitä suorin todiste." into the paragraph that follows or into a heading line. As it stands it is an unmotivated closing summary line.
- [Minor, lesson] `fluorescence` figure (`fig-4-390`). The values `3,40 eV` and `2,38 eV` sit under the baseline with no marker saying they are photon energies. They can be read as level energies. Fix: label them `$hf_\text{UV}=3{,}40\,\text{eV}$` and `$hf_\text{näkyvä}=2{,}38\,\text{eV}$` beside the arrows, or put them on the wave labels.
- [Minor, lesson] `spectra` figure (`fig-3-390`, `fig-row-1280`). The absorption row is labelled `(kuuma kaasu)`, while the running text calls the gas a "kylmä kaasu" for absorption. The Sun's atmosphere is hot enough for the Balmer lines, so the figure is consistent with the Sun paragraph. Even so, the label next to the "kylmässä kaasussa" paragraph and the simulation's "kylmä kaasu" mode can confuse a first-time reader. Fix: write "(Auringon kaasukehä)" or "(kaasu valon tiellä)". Refer to science: is the four-line absorption spectrum right for cold hydrogen?
- [Minor, lesson] Photo `neon-signs-shinjuku` (`theory-1280-2`). The photo sits between the energy-level paragraph and the absorption paragraph. It explains neither of them; its caption concerns continuous versus line spectra, which the section above covers. Fix: move it beside the example, which is about a neon sign, or leave it as it is.
- [Minor, lesson] `## Kaava`, the symbol list "(J tai eV)", "(Hz)", "(m)". These are bare units in plain text. They are probably accepted as unit-only text; if the lint treats them as such, nothing needs doing. Otherwise write them as `$\text{J}$` and so on. The sim readout and the sim canvas look consistent (decimal comma, KaTeX).

## Observations that need no change
- The hero illustration is restrained and legible at 390 px. It has no labels and the prism and beam are in the middle third.
- The `levels` figure is to scale and its units and arrow colours are clear. The `spectra` figure has a shared axis with units. The `greenhouse` figure was not opened, so no judgement is given on it.
- The worked example (`example-390-1`) follows principle → formula → conversions → substitution → result → sanity check. The chains break into aligned rows with `\cdot`. The result "1,94 eV" has its precision reason stated.
- The exercise solutions use `:` for division, `\cdot` and the decimal comma `{,}`. Units are upright with a thin space.
- Finnish: fluent and in one voice. The glossary terms (emissiospektri, absorptiospektri, viivaspektri, energiatila, fluoresenssi) are used consistently. I saw no mechanical AI phrasing.
- The interface at 390 px and 1280 px (sim, stages, hints and solutions open) shows no clipping or overflow. The sim controls and readout are legible.

## Captures opened
contact-1, contact-3, contact-5, contact-6, contact-7; fy8-2-fig-1-390 … fig-5-390; fy8-2-fig-row-1280; fy8-2-sim-390; fy8-2-sim-1280; fy8-2-example-390-1; fy8-2-theory-1280-2; fy8-2-open-exercises-L2-1280-8. I did not open the individual `intro-1280` or `top-*` captures (seen only on contact-1), nor `open-*` states other than the L2 exercise one. I did not open the `greenhouse` figure's capture. I viewed the open exercises (levels 1–3 and solutions) only as thumbnails on contact sheets 5–7, not at full size.

## Scores
Lesson: illustrations 4 · typography 5 · Finnish 4 · accessibility 4
Exercises: illustrations 3 (option figures small, see Major) · typography 5 · Finnish 4 · accessibility 4
