VERDICT: PASS
CONTENT-HASH: 7cbfe68258311b7d
EXERCISES-CONTENT-HASH: 665b27fbb36f8dfa

Audit (not a gate review). Counts: Critical 0, Major 0, Minor 6.

## Findings
- [Minor] lesson.md, worked example step 7 (example-390-2) — the reasonableness display chain starts with a bare numeric expression ("5.0 · 10^-7 Ω·m · 1.0 m : (0.20 · 10^-6 m²) = 2.5 Ω,") with no quantity on the left, and ends with a comma inside the display — breaks the "every chain shows what it computes" rule and leaves the sentence split by the block — fix: begin with "$R_{1\,\text{m}} =$" and move the comma into the following prose.
- [Minor] fig-micro (fig-5/theory-1280-1) — the "electrons" arrow touches its label at 1280 px and the label "I" is small beside the arrow; the current arrow is drawn in violet, a colour the palette reserves for momentum — fix: leave a 6 px gap before the label; check that the violet current colour is intended for FY6.
- [Minor] stage-tutki-390-2 — the experiment's "Simulation readings" table at 390 px is a narrow box with the header "voltage  I (A)": the voltage column has no symbol or unit ($U\ (\text{V})$) and the box is much narrower than the column — fix: header "$U\ (\text{V})$" and let the box use the column width.
- [Minor] sim-1280 — the controls wrap in an uneven order (the Voltage slider sits beside the buttons, Wire length/area on a second row, labels at different heights); usable, but the grouping is not obvious — fix in the shared sim layout, not per lesson.
- [Minor] exercises 3-10 — "MAFY table Resistiivisyyksiä (mafytaulukot.fi)": the Finnish table name is left untranslated in the English task — fix: give the name in English with the Finnish one in brackets, or say "the resistivity table of the MAFY booklet".
- [Minor] exercises 3-16, 3-17, 3-18 (open-exercises-L2/L3 captures) — measurement tables inside the task are narrow, with a 4-line wrapped header ("Voltage across filament lamp and current through it") — fix: widen the table to the card or shorten the header to a caption above it.

## Exercises
Opened the L1, L2 and L3 open captures through the contact sheets. Solution layouts (Given / Find / Principle / Formula / Conversions / Substitution / Answer / Reasonableness) are consistent, chains are aligned and nothing is clipped. The five exercise graphs (pick-curve, pick-k05, pick-k2, pick-flat, lamp-curve) carry quantities and units on the axes, equal-step ticks, and English alt texts. The graph-choice options at card width are small but readable; the tick numbers in the four option graphs are tiny at 1280 px, so the answer is judged by the graph shapes and the axis ranges: acceptable. 3-12 gives the grid and the lamp curve without marking the answer: right. Minor items only: the narrow tables above, and 3-10.

## Checked
contact-1, contact-5, contact-6; fig-2, fig-4, fig-5 (390); sim-1280; example-390-2; stage-tutki-390-2; theory-1280-1. Source of the whole packet read. Not opened one by one: fig-1/3/11, the hint and exit-ticket captures (seen only on contact sheets 1 and 5).

## Scores
illustrations 4 · typography 4 · Finnish (English prose) 4 · accessibility 4
