# Visual audit: fy8-12 (en), lesson

CONTENT-HASH: 09416bd473bec29b (start and end)

## Blocking (Critical/Major)
None found.

## Findings
- [Minor] fig-6 (lead/aluminium graph, `fy8-12-fig-6-390`): the third lead marker (I:I0 = 0.125 at 16.5 mm) has a dashed line to the y axis with no tick label, while 0.50 and 0.25 are labelled. Add a 0.125 tick or drop the line.
- [Minor] fig-3 (tissue bands): the captions "dense ionisation, short distance" and "sparse ionisation" sit on white chips that cover part of the cell row; the "few interactions" label crowds the gamma track at 390 px. Legible, but cramped.
- [Minor] Simulation at 390 px (`fy8-12-sim-390`): the Barrier select, the thickness slider with its "Plates n = 0, thickness d = 0 mm" label and the Source select sit in a staggered two-column grid, so the label sits above the slider but is offset from its own control. The readout "N = – pulses in 10 s" shows a bare dash. The counter box hangs below the table line. Shared sim layout; not blocking.
- [Minor] fig-9 (`fy8-12-fig-9-390`): the y axis label "pulses / min" is plain text, not LaTeX ("every label LaTeX"); the curve starts at the axis with a dot but the y axis has no tick between 0 and 200.
- [Minor] Hero (`top-390`): no labels (intended phenomenon illustration); the beta and alpha arrows are tiny at 390 px.

## Checked
Opened: fig-1, 2, 3, 4, 5, 6, 9 at 390 px; top-390; sim-390; sim-1280; example-390-1; theory-1280-3. Not opened one by one: the other stage captures (relied on the deterministic layout checks in the packet, which were not run: "check_lesson.py has not been run").

## Scores
illustrations 4 · typography 4 · Finnish n/a (English version; wording read natural, no AI-phrase stacking seen in the text opened) 4 · accessibility 4

# Visual audit: fy8-12 (en), exercise set

CONTENT-HASH: 4334b85dabe8a52a (start and end)

## Blocking (Critical/Major)
None found.

## Findings
- [Minor] `exercises.json` L2-06 solution (`open-exercises-L2-1280-5`): the part labels run on inside paragraphs ("… which is about 2√N. c)" ends the b) paragraph and the c) display box follows), so label c) is stranded at the end of the previous line. Put each part on its own paragraph.
- [Minor] Unit 1/s (the 12-23 solution, `open-exercises-L3-1280-9`): written as a small stacked fraction after the number ("16.4 1/s", "1 Bq = 1 1/s"); the "1 1/s" reads like a mixed number. Write `\text{s}^{-1}` or `\text{Hz}` with a thin space.
- [Minor] 12-22 (`open-exercises-L3-1280-5`): the data table's caption wraps in a narrow column ("Pulses of a GM counter in 60 s" in five lines) and the table is only about 140 px wide, leaving the card half empty. Widen the caption.
- [Minor] Task input units ("mm", "%") beside the answer boxes are plain text outside the answer box; the convention is LaTeX in text, an input suffix is arguably exempt.

## Checked
Opened: open-exercises-1280-3 (L1 water-layer solution), L2-1280-5 and -6 (uncertainty and multiple-choice with feedback), L3-1280-5 (table task) and -9. The graph task figure `fy8-12/tuntematon` is shown through fig-9: all values the task needs are readable (grid 2 mm and 50 pulses/min), its English description is in `figures.json` and does not give the answer away. Other exercise captures not opened.

## Scores
illustrations 4 · typography 4 · Finnish n/a (English) 4 · accessibility 4
