VERDICT: FAIL
(PR 2.5a, round 1. No content hash in this packet.)

## Blocking
- [Major] a-ex3 (s-a-ex3-360.png) — the chain writes the Celsius readings as kelvin: "ΔT_bare = 45.0 K − 31.5 K = 13.5 K" and "45.0 K − 37.2 K = 7.8 K". The data are 45.0 °C, 31.5 °C and 37.2 °C. A student reads that the water was at 45 K, which is the unit error the page warns about. Fix: write "45.0 °C − 31.5 °C = 13.5 K" and "45.0 °C − 37.2 °C = 7.8 K". The sentence that a difference of 1 °C is 1 K can stay.

## Polish
- [Minor] readings (s-readings-360.png) — at 360 px the table loses its header row. Each row starts with a bare "0", "2", … with no "Time (min)", so it is unclear that these are minutes. At 1280 px the table is only 377 px wide with no column lines, so the student cannot see where the cells to fill are. Fix: label the row-start cell "Time (min): 0" on a phone, or restore the header; add visible cell borders.
- [Minor] work-activities (s-work-activities-360.png) — the line breaks after the opening bracket, leaving "(" alone on one line and "3 min)" on the next, in items 1 and 2. Fix: keep "(" and the maths together with a non-breaking space or `\text{ }`.
- [Minor] exercises, item 3 — "Use the data for exercise 3" sits inside exercise 3 itself. Fix: "Use the table 'Data for exercise 3'". The block `ex-data` is also not next to the exercise on the page, so the reader has to look for it.
- [Minor] fig-cooling (s-fig-cooling-360.png, cooling-curves.svg) — the figure is clear: axes with quantities and units, the markers and dashes differ as well as the colours, the caption says "practice values", and the labels are legible at 360 px. Two small points. The figure has 5-minute points while students read every 2 minutes. The red and blue lines match no project convention and none is needed. Fix: add "(example, one reading every 5 min)" to the caption.
- [Minor] a-ex6 / a-claim — the notation of the answers differs: the chain gives "960 W" and the answer "9.6·10² W"; the claim block says "the claim is safe from one test" (awkward). Fix: give one form (for example "$9.6\cdot10^{2}\,\text{W}$" throughout) and write "the difference is large enough to trust".

## Checked
- Opened lesson-2-360.png (overview only; too small to read), s-fig-cooling-360 and -1280, s-readings-360 and -1280, s-challenge-criteria-360, s-exercises-360, s-work-activities-360, s-a-ex3-360, s-a-ex6-360, and the source of cooling-curves.svg.
- Not opened individually: answers-*.png, s-safety, s-wrapup, s-a-ex1, s-challenge-criteria-1280. They were judged from the packet text only.
- Typography: KaTeX renders with aligned chains in a-ex3 and a-ex6, with units upright and thin-spaced. Decimal point and `\cdot` are used consistently. Plain numbers in the prose of the packet: none found.
- Language: English is clear and direct, with no AI filler. Instructions are numbered and the order of the model answers follows the standard.

## Scores
illustrations 4 · typography 3 · Finnish (English text) 4 · accessibility 3
