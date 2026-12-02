VERDICT: PASS (audit; one Major shared-component finding that may wait)
CONTENT-HASH: 717581791b04f4d7 (exercises cf7a8a854854967f)

## Findings
- [Major, shared component] exercise cards, `open-exercises-1280-1.png`, L2/L3 captures (tasks 5-3, 5-4, 5-9, 5-12, 5-16, 5-17, 5-19) — the "expand" icon at the card's top right overlaps the first line of the task text; the last word is clipped ("…the potential of the point", "…flows through it.", "…in this"). Evidence: capture at 1280 px, first text line runs under the icon. Fix: reserve right padding on the task's first paragraph (shared task-card CSS), never per lesson. It is not a content defect, so it may wait for a shared PR, but it affects every chapter.
- [Minor] fig-6 (`fig-6-390`) — the drop labels "-3.0 V" and "-6.0 V" are text beside the line, and R2 stands for the parallel pair R2 and R3; the figure does not say so. Fix: add "R_2 \parallel R_3" under the last band or say it in the caption.
- [Minor] `sim-1280` — the red voltmeter lead crosses the whole circuit and the potential graph; legible, but it hides the R1 label's neighbourhood. Fix (optional): route the lead around the circuit.
- [Minor] exercise 5-19 solution, `open-exercises-L3-1280-7` — intermediate value "0.1333 A" has four figures, while the data carries two; the rounding is not shown. Fix: write the exact fraction or "≈ 0.13 A" and round only at the end.

## Exercises
Exercise figures (5-5 graph, 5-11, 5-18 circuits) are clear, give every value the task needs and give no answer away; solutions follow the seven-step form, chains aligned, answers boxed. The only finding is the expand-icon overlap above. No plain unit in prose was found (plain units only in aria-labels).

## Language / typography
English reads naturally; Kirchhoff terms, "junction", "loop" and "zero point" are consistent. KaTeX renders cleanly, units upright with a thin space, display chains aligned.

## Scores
- illustrations 4: all six figures legible at 390 px, colour convention kept, minor labelling gap in the graph.
- typography 5: clean KaTeX, aligned rows, no clipped formula seen.
- language 5: fluent, terms consistent, one voice.
- accessibility 4: good alt text; the clipped task text next to the icon lowers it.

## Checked
contact-1, contact-5, contact-6; fig-4, fig-5, fig-6 at 390; sim-1280; open-exercises-1280-1; hero and junction, circuit and prediction figures via contact-1. Not opened individually: stage captures at 390, experiment captures, L3 parts beyond contact-6 (judged from the contact sheet).
