VERDICT: FAIL

Lesson 10 · Apollo 13, round 2. Opened 31 of 31 captures: after-390-01..19 (19) and after-1280-01..12 (12). The three SVGs (l10-*.svg) could not be rasterised here (no renderer); I judged them as rendered inside the page captures (fig-chain 390-01 and 1280-01, fig-budget 390-12/13 and 1280-08, fig-adapter 390-13 and 1280-08) and checked the SVG sources for text only.

## Major
- [Major] tables budget-table and budget-record at 390 px (after-390-09, 390-10, 390-11) — the round-1 fix for the headers is half done. On the phone layout every row shows the raw source text "Full power in $\text{W}$", "Minimum in $\text{W}$" and "Chosen power in $\text{W}$" (dollar signs and \text{W} visible), 8 + 8 + 9 times. At 1280 px the same headers render correctly (1280-05, 1280-06). New defect from the fix; the phone is the main device. Fix: the row label that the phone layout copies into the cell (a data-label or ::before attribute) cannot hold KaTeX; use the plain text "Full power (W)" there, or have the phone label rendered as maths, or give a plain-text label to the phone and the LaTeX to the table header.

## Fixed since round 1
- Figure 2 caption: 1400 W, 480 W, 600 W and 540 W are now LaTeX (390-13, 1280-08). Major closed.
- "(6 min)", "(15 min)" and "(3 min)" no longer leave an orphan parenthesis (390-02, 390-09, 390-15, 390-17, 1280-01).
- Fig-adapter: the repeated inner line is gone and the leader ticks are removed; the part labels sit above the parts. Clear.
- No new overflow or clipped formula anywhere at 390 or 1280 px; solutions open and complete.

## Polish
- [Minor] l10-energy-budget.svg (1280-08, 390-13) — "with reserve: 540 W" still ends on the orange 540 W line (the "W" touches it) and "all systems full: 1400 W" still ends flush with the bar's right edge. Fix: right-align the 1400 W label a few px inside the bar and move the reserve label left or above the line.
- [Minor] l10-energy-budget.svg at 390 px (390-12/13) — labels about 11 px on screen; the axis ticks every 200 W carry no label for 600 W apart from the printed ones. Acceptable; enlarge the type if the figure is touched again.
- [Minor] challenge-steps item 1 (390-15, 1280-09) — "predict which joint will fail first? Write it down." is a statement ending in a question mark. Fix: "predict which joint will fail first. Write it down."
- [Minor] 390-01 shows the header dropdown open over the title; capture state, not a page defect.

## Checked
- All 19 phone and 12 desktop captures opened at readable size; figures 1-3, formulas, tables, solutions, hints and the wrap-up checked.

## Scores
illustrations 4 · typography 3 · Finnish n/a (English-only lesson; English plain and fluent) · accessibility 4
