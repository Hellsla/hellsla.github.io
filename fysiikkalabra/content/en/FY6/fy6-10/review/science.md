VERDICT: PASS
CONTENT-HASH: 0bfbafdba24ed376

## Blocking
- none

## Polish
- content/en/FY6/fy6-10/inquiry.json (koe-2 conclusion `model`) — the experiment now asks about field lines for same-sign and opposite-sign charges, but the model answer describes only the opposite-sign case, and "ended at the negative charge" holds for all lines only when $\lvert q_2\rvert = \lvert q_1\rvert$ (with unequal charges some lines go off to far away) — add one clause, e.g. "with charges of the same sign the lines run outward from both and none joins them; with opposite signs lines run from the positive charge to the negative one".

## Checked
- delta review: koe-2 intro, conclusion prompt, model answer and new criterion judged against sim.js `fieldLines`.
- The sim already has the *Field lines* control (`selField`, label "Field lines" in lang/en.json); the experiment's instruction refers to something that exists.
- The sim's field: superposition of two point-charge fields $\propto q\,\hat r/r^2$, lines traced along $\overline{E}$ from positive charges and against it from negative ones, arrowheads along the field, line count proportional to $\lvert q\rvert$; it matches the lesson's qualitative point-charge picture and the glossary entry *pistevaraus*.
- New criterion (outward from a positive charge, inward to a negative one) is correct physics and is something the student can see in the sim.
- Field lines stay qualitative, as the slot's clarification says (point-charge field only qualitatively); no field-strength formula introduced.
- Numbers in the model answer unchanged (3.99, 0.999, 0.250, 2.00 mN) and passed earlier.
- Picture files and lesson.md changes: teacher-approved figures, not mine to judge here.
- No physics-guardrail break; hash 0bfbafdba24ed376 same at start and end.
