AUDIT (visual, full) fy6-14 · CONTENT-HASH: 45629dba57e420f0 (exercises 5bb4e6ce076f9a5c)

## Findings
- [Major] lesson.md `ominaiskayra` (fig-3-390, 1280 too) — the in-plot legend labels "punainen LED" and "sininen LED" run into the black piidiodi curve (the "D" of "LED" touches the line at x≈0,8 V; verified on an enlarged crop). A line over a label breaks the figure rule "no line over a label". Proposed fix: move the legend into free space (right of the blue curve, x 3,2–4 V, or end-of-curve labels in the curve colours, as NOTES §3 asks) or shorten to "Si", "punainen", "sininen". Figure is teacher-approved (carried), so the change needs teacher approval; may wait if the teacher declines.
- [Minor] lesson.md "Miksi LED tarvitsee etuvastuksen" — one paragraph of about 165 words with several ideas (kynnys, paristo, virtarajoitus, vakiovirtalähde, hehkulamppu); house limit about 120. Proposed fix: split after "…rikkoutuisi." into a "Miksi" paragraph and a "Miten virtaa rajoitetaan" paragraph.
- [Minor] lesson.md — the sentence "Hehkulampun langan resistanssi kasvaa … lamppu rajoittaa itse virtaansa" appears twice (Diodi-section and etuvastus-section), the second is an unneeded repeat. Proposed fix: drop it from the etuvastus paragraph, keep it where the lamp is compared with the diode.
- [Minor] lesson.md `kenno` (fig-4) — peak label "$U_\text{t}$" and "$I_\text{k}$" sit close to the axes' points; legible, only tight at 390 px. No fix required.
- [Minor] fig-6 `teho` — the upper graph's y-axis shows no tick for 0 or the highest gridline (250) while the lower graph labels 0 and 1,0; small inconsistency between the two panels. Optional.

## Exercises
Opened exercises-1280-1 (L1 incl. open solution), L3-1280-3 and fig-9-390 (ex-kenno). Layout, LaTeX units (case endings "$9{,}0\,\text{V}$:n", "$1{,}0\,\text{k}\Omega$:n"), one-chain Sijoitus rows aligned at "=" and the Vastaus/Järkevyys blocks read well; no plain-text quantity, ×, ÷ found by grep. Task texts keep situation first, question last. ex-kenno figure has axes, units, 1 V/50 mA grid; gives the values the task needs without marking the answer. No Critical/Major exercise findings. [Minor] fy6-14-L2-07 — the student's quoted solution ends `$$…$$.` so the closing quote and full stop come after a display block and read orphaned; put the quote's end mark inside the text before the display or drop the final full stop.

## Checked
contact-1 and contact-4 sheets; fig-1 (hero), fig-2, fig-3 (plus enlarged crop), fig-4, fig-5, fig-6, fig-9 at 390 px; sim-1280 and sim controls via contact sheets; worked example 390 (contact); exercise captures above. Not opened individually: L2 captures, exit-ticket and inquiry stage captures beyond contact sheets (deterministic layout checks clean).

## Scores
illustrations 4 — clear, consistent palette and units; one legend/curve overlap in fig-3.
typography 5 — KaTeX chains aligned, units upright, decimal comma and \cdot consistent.
Finnish 4 — fluent, glossary terms consistent; one over-long paragraph and one repeated sentence.
accessibility 5 — informative aria-labels with scale statement, readable at 390 px, no overflow, controls clear.
