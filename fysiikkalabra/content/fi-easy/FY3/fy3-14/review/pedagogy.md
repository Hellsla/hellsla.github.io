VERDICT: PASS
CONTENT-HASH: 74c7ce7c9c11bcc6

## Blocking

## Polish
- lessons/FY3/fy3-14/sim.js — the readout ("Lopputila: T = 0,0 °C, jäätä jäljellä 24,7 g") and bars answer prediction 1 before Sekoita is pressed — show the final state only after mixing.
- content/fi-easy/FY3/fy3-14/inquiry.json:99 (ennuste-2 feedback) — revealed at koe-2's second row, it states the 12.6 g that koe-2's numeric question asks; kept in Polish because it is only a subtraction of the two rows just recorded — replace that question with one the reveal does not answer (e.g. the heat used to warm the ice), or drop it.
- content/fi-easy/FY3/fy3-14/inquiry.json:85 (ennuste-2 prompt) — "In both experiments some ice is left" at 25 °C gives away that ice is left at 20 °C (prediction 1) — ask only for the difference.
- content/fi-easy/FY3/fy3-14/inquiry.json:330 — "yhtä suuri kuin jään sulaminen ja sulamisveden lämpeneminen" — "yhtä suuri kuin jään sulamiseen ja sulamisveden lämpenemiseen kuluva lämpö".

## Checked
- Fix confirmed: prediction 1's correct-option feedback no longer states 26.6 °C, so koe-1's question and the conclusion prompt are open.
- Full packet of this language read: lesson.md, inquiry.json, exit ticket, sim-spec.
- Contact sheets 1-3 of this language viewed; exercise-only sheets and single captures not opened.
- No new preview run; reveal timing judged from test_inquiry.py and the previous round's preview.
- Path, prerequisites, opening question, variable control, staged example, check distractors and exit ticket are sound.
- Figures legible and beside their text; phone captures show nothing clipped that blocks use.
- Core path fits one lesson (secondary items optional).
- Exercises not judged (reviewed apart).
