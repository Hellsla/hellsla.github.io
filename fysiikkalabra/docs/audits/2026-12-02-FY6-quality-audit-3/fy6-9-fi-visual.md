VERDICT: PASS
CONTENT-HASH: 9b94a40210b9ca99

## Blocking
(none)

## Polish
- [Minor] fy6-9-intro-1280.png, Pohjatiedot — "napajännite on" and "U = E − R_sI" appear glued together ("onU"), as does "P = UI, ja". The source has a space (`on $U = …$`), so the link's underline and the math margin hide it — check the `.prior-link` math spacing in the shared component.
- [Minor] fy6-9-fig-5-390.png (potentiaali) — the labels "−0,88 V", "−0,22 V" and "−3,40 V" sit well below their segments, and the "3,62 V" label sits above the curve. At 390 px the pairing of a label with its step takes a moment. Move the labels closer to their bands.
- [Minor] fy6-9-fig-6-390.png (energia) — the two orange sisäenergia arrows are thin next to the 7,6 Wh arrow. The aria-label says width is proportional to energy, so check that the 1,1 Wh and 0,3 Wh widths really are in the 11:3 ratio.
- [Minor] fy6-9-stage-tutki-390-2.png — the "Simulaation lukemat" table has narrow, cramped header cells (I (A), E (V)). It is readable but dense.

## Checked
- Figures fig-2 to fig-6 at 390 px, opened. Fig-1 (hero) is seen at full size in intro-1280.
- intro-1280, theory-1280-2 (including the latauspiiri figure beside its paragraph), example-390-1 (stages 1–5), sim-390, stage-tutki-390-2 (experiments 1–2).
- The built page shows decimal commas in KaTeX output (for example `3,85 V`, `0,50 V`). The decimal points in the packet are not an artefact on the page.
- Not opened: the exercise captures and the exit ticket. This audit covers the lesson page only.

Evidence summary:
- The purku-lataus diagram is clear. The internal arrows in the akku point opposite ways, the energy arrows reverse, and the current arrows are violet, apart from force red and velocity blue.
- The kapasiteetti graph has units on both axes, a shaded area, and an honest scale.
- The latauspiiri diagram has consistent notation, and the dashed akku box separates E from R_s.
- Worked-example chains are aligned at `=` with fractions in display form. Calculation order is principle → formula → substitution → result.
- Finnish: fluent, with one voice and consistent glossary terms (akku, paristo, napajännite, nimellisjännite). No stacked AI phrases.
- One awkward spot: "Laturin nousu 4,5 V on yhtä suuri kuin laskujen … summa" is a little clipped, but unambiguous.
- Number-plus-unit text is LaTeX throughout. In the Tiivistelmä and Kaava sections, "(Ah tai C)" is plain text in unit lists. That is acceptable (a unit name only, no number).

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
