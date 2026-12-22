VERDICT: FAIL

Lesson 10 · Apollo 13 (transatlantic-lesson-10). Opened 31 captures: after-390-01..19 (19) and after-1280-01..12 (12), plus the SVG sources of l10-energy-budget.svg, l10-adapter.svg and l10-failure-chain.svg (headers, font sizes, geometry).

## Major
- [Major] fig-budget (CAPTION, Figure 2; after-390-07, after-1280-04) — the caption writes "1400 W", "480 W", "600 W" and "540 W" as plain text (it renders in the sans body font, not as maths) — the house rule: every number with its unit is LaTeX, and a plain one in new text is Major — wrap each in `$1400\,\text{W}$`, `$480\,\text{W}$`, `$600\,\text{W}$` and `$540\,\text{W}$`.

## Minor
- [Minor] fig-budget (l10-energy-budget.svg; after-1280-04) — the label "with reserve: 540 W" ends on the orange 540 W line and the "W" touches it. The label "all systems full: 1400 W" ends flush with the right edge of the pink bar, with no margin. The orange and dashed lines are only 24 px apart. Fix: move the reserve label left or above the line, and give the 1400 W label a few px of padding inside the bar.
- [Minor] fig-budget at 390 px (after-390-07) — the figure scales to about 0.56, so the 20 px labels are about 11 px on screen. They are legible but small. The tick marks every 200 W carry no labels, so the dashed 600 W line sits between labelled ticks. Fix: label every 200 W or enlarge the type to 24 px.
- [Minor] fig-adapter (l10-adapter.svg; after-390-13, after-1280-10) — the in-figure line "one shape joins a square and a round opening" repeats the caption. The short tick marks under "square, a / adapter / round, d" point at nothing definite, and the round part is tiny, about 40 px. Fix: drop the inner line and draw the ticks as leader lines to the parts.
- [Minor] activities and challenge-steps (after-390-02, after-390-09, after-390-15, after-1280-01, after-1280-06) — the opening parenthesis of "(6 min)", "(15 min)" and "(3 min)" is left at the end of a line and the maths drops to the next. Fix: a non-breaking space before the math, or put the whole "( … )" in one nowrap span.
- [Minor] tables budget-table and budget-record (after-390-10, after-390-11) — the column headers "Full power (W)", "Minimum (W)" and "Chosen power (W)" have plain units and wrap awkwardly on a phone ("Chosen power / (W)"). In the phone layout the Your budget rows show empty labels with no visible place to write, which is acceptable because the task says to use the notebook. Fix: use `$(\text{W})$` in the headers.

## Checked and fine
- Figure 1 (fig-chain, 390 and 1280): legible, no overlap, the colour of the key boxes is not the only cue, and the alt text matches the five boxes.
- Formulas and tables: all calculation rows are aligned with equals signs, and none are clipped at 390 px (budget, event, Exercises 1–6, check answers). Tables stack legibly on the phone. The solutions are open and complete.
- The same page structure, safety box and caption style as Lessons 5–8. The capture 390-01 shows the header dropdown open over the title; it is a capture state, not a page defect.

## Scores
illustrations 3 · typography 4 · Finnish n/a (English-only lesson; English fluent and plain) · accessibility 4
