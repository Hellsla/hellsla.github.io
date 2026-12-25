VERDICT: FAIL
CONTENT-HASH: 19a972922bf5f532

## Blocking
- [Major] inquiry.json, task avoin-1 title (stage Investigate, stage-tutki-390-3): the collapsed summary breaks "How long does the formula $v = g\,t$ hold in air?" into flex columns, reading "How long / does the / formula | v = gt | hold / in / air?" at 360 and 390 px, with the same split at 1280 px. The student cannot read the title in order. Fix: remove the maths from the title ("How long does the free-fall formula hold in air?"), or wrap the summary title in one span (shared code).

## Polish
- [Minor] sim at t = 0: the enlarged ring of ball A partly hides the origin label 0. Reduce the ring or move the label.
- [Minor] inquiry.json, avoin-1 model answer: one paragraph of about 150 words. Split before "Air resistance depends".

## Checked
- batch delta review: sim-390, sim-1280, t25/t50/t100, stage-tutki-390 1-3, listed figures, fig-row-1280, plus my renders of the new task (summary at 360/390/1280, opened model answer at 390/1280).
