# Visual audit: en FY8 fy8-8 (lesson and exercise set), round 1

Content hash (lesson, --lang en): see end of file. Packet hash was 8222993559c4d413; deterministic checks were not run in the packet.

## Critical
None.

## Major
None.

## Minor
1. lesson.md, fig `spectrum` (task figure, capture fy8-8-fig-2-390): the background curve ends in a visible step down at about 1050 keV, which looks like a plotting artefact and is not explained. The y axis title "number of photons" gives no unit, while the description says arbitrary units. Fix: smooth the background or end it before the peaks; write "number of photons (arb. units)" in the axis title.
2. lesson.md, fig `decays` (fig-5-390): the label "excited state *" sits below the gamma nucleus and touches the dashed divider; it is not clearly tied to the nucleus. Fix: move it under the nucleus with a little more clearance, or make it a short caption.
3. lesson.md, theory at 1280 (theory-1280-2): the `decays` figure is set beside two short paragraphs, which leaves a tall empty gap under the heading "Energy levels of the nucleus and the gamma spectrum". Also "beta plus decay (" ends a line and "Z - 1)" starts the next one. Fix: shared figure-placement logic only; for the text, keep "($Z - 1$)" unbroken.
4. lesson.md intro (intro-1280): the prior-knowledge item "$E = hf = \tfrac{hc}{\lambda}$" renders with a cramped, small fraction inside link text. Likewise the exercise solution in L2-1280-5 ("$\tfrac{1.24}{0.60}\,\text{pm}$"). Fix: write them as "$E = hf$" or use a colon, "1.24 : 0.60".
5. exercises.json task 8-13 (L2-1280-5): part c) writes "a β⁺ decay" in plain text. Fix: "$\beta^+$ decay" as in the lesson.
6. Sim (sim-390): chart tick labels ("92 U", "82 Pb", N ticks) are small, about 10 px on the phone canvas. Not blocking, since the readout repeats the values. Possible fix: a larger font, or fewer ticks.

## Checked
Contact sheets were not opened. Opened: fig-1, fig-2, fig-3, fig-4, fig-5, fig-6 and fig-7 at 390; sim-390; intro-1280; theory-1280-2; example-390-1; stage-tutki-390-2; open-exercises-1280-1; open-exercises-L2-1280-5; open-exercises-L3-1280-3. Not opened: the other exercise captures, sim-1280, the open-* tarkista and ennusta states, and the exit ticket. The text of lesson.md and inquiry.json was read in the packet up to line 625 only; the rest of the packet (exercises.json and solutions.md text) was not read. The Finnish quality score is limited to that part of the text.

Language and typography: the English is fluent with one voice. The glossary terms (nucleons, isotopes, alpha, beta and gamma decay) are used consistently. The maths is KaTeX throughout: units upright with a thin space, `\cdot` for multiplication, decimal point (correct for English), the formula order principle, then symbols, then substitution, then result. No `\times` or plain-text quantities were seen. The worked example's stage layout is clear at 390 px.

## Scores
illustrations 4 · typography 4 · Finnish (English prose, partial reading) 4 · accessibility 4
Hash lesson en: 8222993559c4d413
