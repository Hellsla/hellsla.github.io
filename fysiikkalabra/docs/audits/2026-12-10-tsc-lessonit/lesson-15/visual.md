VERDICT: PASS

## Blocking
(none)

## Minor
- Figure 2 (`l15-caption-parts.svg`) at 390 px: the axis labels `0` and `15` and the in-figure caption lines render at about 10-12 px (viewBox 640 shown about 345 px wide). Legible but the smallest text on the page. Fix: raise the axis labels from 20 to 26 and the caption lines from 22 to 26, or crop the viewBox so the scale is larger.
- Figure 2, caption line 2 and the y-axis title: "20 min" is typed inside `\text{...}`, while the bar labels use `$13.5\,\text{K}$`. Use `$20\,\text{min}$` there for consistency with the project rule on numbers with units.
- Fact-check list lead: "A not yet is useful: it tells the writer what to do." reads awkwardly. Fix: "An answer of “not yet” is useful: it tells the writer what to do."
- Exercises intro: "About 5 to $10\,\text{min}$": the 5 is plain and the 10 min is LaTeX. Fix: "About $5$ to $10\,\text{min}$".
- Wrap-up lead: "7 min, then the check yourself (3 min)" is not grammatical. Fix: "Mission Log entry: $7\,\text{min}$. Then check yourself: $3\,\text{min}$."
- `after-1280-12.png` is an empty 1 px strip (capture artefact, not a page fault).

## Checked
- Opened all 17 captures `after-390-01..17.png` and all 12 captures `after-1280-01..12.png`.
- Figure 1 (editorial path): transparent background (no plate rect), palette consistent (neutral, red for permissions, blue for the result), colour never alone (every box is numbered and labelled), labels about 13-15 px at 390 px, nothing clipped. At 1280 px it sits beside the objectives and is large but clear.
- Figure 2 (caption parts): transparent. Bars to scale (13.5 K and 7.8 K at 10 px per K), axis starts at 0, labels give units, "example values" stated in the figure and in the caption. Alt text and caption are complete, and the caption says the values are example values.
- Maths: the aligned rows in Exercises 2 and 6 and in the check answers are tidy, with the answer on its own row and `\cdot` used. Numbers carry units in LaTeX. Decimal point (English). 5.7 K = 13.5 K - 7.8 K is consistent throughout.
- Layout: single column, tables turn into stacked rows at 390 px, the activity strips and boxes are fine, no overflow. The input / work / wrap-up phases are clear. The partner segment is marked "planned / to be confirmed" and the async route is given. The Book Club line is present.
- Editorial quality: simple, clear English for non-native speakers, one voice, no names or travel promises. Using 120 words per minute from Lesson 11 is acceptable because the page cites it and says "about".

## Scores
illustrations 4 · typography 5 · English 4 · accessibility 4
