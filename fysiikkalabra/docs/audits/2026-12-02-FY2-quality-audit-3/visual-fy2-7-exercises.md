# Visual audit fy2-7 exercises, hash a087415b76d715f9, round 1

## Findings
No Critical or Major issue found.
- [Minor] open-exercises-L3-1280-6 (the "eniten säästää" task, SIJOITUS): case A is shown as an aligned multi-row chain, B and C as single rows with a trailing full stop, and the closing text "Eniten säästää A, ja" ends in a dangling "ja" before a fraction chain. Uneven blocks; use one form for A, B, C and end the sentence before the chain ("Eniten säästää A, joten laitoksen säästö on").
- [Minor] open-exercises-1280-3 / L2-1280-3 (7-4, 7-13): answer pills "120 MW" and "1200 kWh" carry two to four figures ambiguously; 7-4 explains its two figures, 7-13 shows "1200 kWh" with no stated figure count. Add a sentence on significant figures to 7-13, as in the other solutions.
- [Minor] open-exercises-1280-1 (7-2): the figure (reused energy-flow diagram) has no new alt-style caption in the task; the task text says "Kuvassa", fine, but the sähkö stream is irrelevant to the question and may distract. Optional: note "Tarvitset vain alempaa virtaa", already done in the solution only.
- [Minor] stage-exercises-390-1: the unit next to the input ("MWh", sans) differs from the unit in the task text and answer (KaTeX serif). Project-wide convention, noted only.
- Recurrence with the earlier audit not checked.

## Checked
stage-exercises-390-1; open-exercises-1280-1, -3; open-exercises-L2-1280-3; open-exercises-L3-1280-2, -6. Not opened: remaining open-exercises parts; the exercises' phone views are covered by layout checks (all passed in the packet). Typography of solutions judged from these parts only.

## Scores
- Illustrations 4: the only figure is the shared energy-flow diagram, clear at 1280 (labels LaTeX, green/orange stream distinct); Sankey widths match 96/91 %.
- Typography 5: aligned "=" chains, fractions with \dfrac in display, units upright with thin space, decimal comma.
- Finnish 4: instructions clear (situation first, question last, unit named); one dangling "ja" and a few "Tulos on hieman suurempi, koska" constructions that are slightly stiff.
- Accessibility 4: 17+ px text, controls large, solutions behind locked buttons, no clipping in the parts viewed.
