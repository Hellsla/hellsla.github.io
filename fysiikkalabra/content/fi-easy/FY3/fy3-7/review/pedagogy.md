VERDICT: PASS
CONTENT-HASH: d42e84278cd9d17e

## Blocking
(none)

## Polish
- content/fi-easy/FY3/fy3-7/inquiry.json:310 — the new sentence "Häviöitä ei ole, joten kaikki kuumentimen energia kuluu höyrystämiseen" repeats the sentence before it — "Häviöitä ei ole, joten tämä on kuumentimen koko energia. Teho on energia jaettuna ajalla."
- content/fi-easy/FY3/fy3-7/inquiry.json:400 — the no-losses justification now follows the step it justifies ("all the heater's energy goes to vaporisation") — state no losses first, then that all of Pt vaporises water.
- content/fi-easy/FY3/fy3-7/inquiry.json (check-c2) — still open: repeats pred-1 and the theory stop question — test transfer instead, e.g. power lowered while boiling continues.
- content/fi-easy/FY3/fy3-7/inquiry.json:400 (check-2 solution) — still open: "Vesi vei lämpenemiseen vain 2,0 min" — "Veden lämpeneminen vei vain 2,0 min".

## Checked
- Read: the delta packet (diff and previous report) and a grep of the changed lines; not the whole lesson.
- Diff: the two solution principles replace "energy is conserved because there are no losses" with "no losses, so the energy goes to vaporisation/the water"; the causal direction is now right and a student can follow both.
- No answer, number, option or feedback changed.
- Captures and figure source not opened (wording-only diff); the figure-label finding from earlier was not re-checked. Simulation not run.
