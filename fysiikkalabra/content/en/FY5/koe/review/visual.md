VERDICT: PASS
CONTENT-HASH: a4edd12b9bfc5402

## Blocking

## Polish
- [Minor] fy5-k3-fbd — the English label $\text{towards the centre of the Earth}$ (31 characters, box 332 wide at 24 px) is about 30 % longer than the Finnish one in the capture — it should still fit the 600-wide view box and clears the arrows. If it comes close to the box edge when rendered, shorten it to $\text{towards the Earth's centre}$.
- [Minor] solutions.md — the headings `### Yleisiä virheitä` and `### Hyväksytään myös` are Finnish in the English file. If the English page prints them as they are, a reader sees Finnish headings. They may be structural keys that the build translates. Check the English page, and if it shows them untranslated, use "Common mistakes" and "Also accepted".
- [Minor] fy5-k1 e and i (figures fy5-k1-osc, fy5-k1-doppler) — the packet does not collapse their bodies. I judged them from the Finnish captures, where all labels are only $x$, $v$, $t$, $f_0$, A–D and so are language-neutral. Confirm that no Finnish word remains in the English variants.
- [Minor] The English decimal point is used consistently in the text, tables and graph ticks ($0.2$, $0.667$, $4.02\,\text{s}^2/\text{m}$). The Finnish captures still show the decimal comma (for example "0,2" in fig-6 and fig-8), so the English graph labels cannot be checked in a capture. I read them from the inventory (`$0.2$ … $1.4$`, `$0.1$ … $0.4$`), where they are correct.

## Checked
- Captures cannot be made for the English koe page, so I used the Finnish captures of the same figures. The geometry is identical and only the label text differs. I read the English labels from the packet inventory and the SVG source.
- Opened: fig-1 (k1 oscillation graphs), fig-4 (board FBD), fig-5 (camera FBD), fig-6 (T²(l) graph), fig-7 (standing waves), fig-8 (2d(t) graph) at 390 px. Not opened: fig-2 and fig-3 (see Polish) and the page and stage screenshots (a layout survey of the Finnish page was already done in its own review).
- Labels: the Finnish solmu and kupu labels S and K appear in English as N and A (N, N, N, A, A in the inventory), so no Finnish is left in the figures. Axes carry quantity and unit, measurement points are filled dots, the fitted line is separate, and the read-off points are ringed and dashed. Force is red, velocity blue and acceleration orange.
- Text: numbers with units are LaTeX, `\cdot` is used for multiplication, colons for division, the decimal point throughout, and the English reads fluently and in one voice. I found no plain quantity in the packet text.
- Content hash unchanged at the end (a4edd12b9bfc5402).

## Scores
illustrations 4 · typography 4 · Finnish (English prose) 4 · accessibility 4
