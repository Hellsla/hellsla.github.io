VERDICT: PASS
CONTENT-HASH: 2f99d7ca471eaa27

## Blocking
(none)

## Polish
- content/fi/FY3/fy3-7/inquiry.json:307 — the new sentence "Kun häviöitä ei ole, kaikki kuumentimen energia kuluu höyrystämiseen" repeats the sentence before it — "Koska häviöitä ei ole, tämä energia on kuumentimen koko energia, ja teho on energia jaettuna ajalla."
- content/fi/FY3/fy3-7/inquiry.json:397 — the no-losses justification now follows the step it justifies ("all the heater's energy goes to vaporisation") — state no losses first, then that all of Pt vaporises water.
- content/fi/FY3/fy3-7/inquiry.json (check-c2) — still open: repeats pred-1 and the theory stop question — test transfer instead, e.g. power lowered while boiling continues.
- content/fi/FY3/fy3-7/inquiry.json:397 (check-2 solution) — still open: "Vesi vei lämpenemiseen vain 2,0 min" — "Veden lämpeneminen vei vain 2,0 min".

## Checked
- Read: the delta packet (diff and previous report) and a grep of the changed lines; not the whole lesson.
- Diff: the two solution principles replace "energy is conserved because there are no losses" with "no losses, so the energy goes to vaporisation/the water"; the causal direction is now right and a student can follow both.
- No answer, number, option or feedback changed.
- Captures and figure source not opened (wording-only diff); the figure-label finding from earlier was not re-checked. Simulation not run.
