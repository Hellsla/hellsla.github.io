VERDICT: PASS
CONTENT-HASH: ddbb49a49b8af9ad

## Blocking

## Polish
- inquiry.json:419 — the criterion still says "the amount of matter", while the Finnish version now says how much matter the object contains — optionally "how much matter an object contains", as in lesson.md and the model answer.

## Checked
- Delta only (inquiry.json); the rest stands as passed earlier.
- Conclusion model answer: a force meter measures force, not mass; right, and consistent with the same 10 kg giving 98.1 N on Earth, 16.2 N on the Moon and 248 N on Jupiter (recomputed; g values match sim.js).
- check-2 recomputed: 440 N / 50 kg = 8.8 m/s²; the mistake values 0.114 and 44.9 are right.
- check-2 rounding reason: 440 N has three significant figures by the house rule, 50 kg two, so the mass limits the answer to two; the new reason is right.
- check-3 (criterion unchanged in this language): "amount of matter" is the everyday sense, not the mole quantity, and agrees with the model answer and the theory.
- exp-2 marked core: setup unchanged; mass locked at 10 kg, only the body varies, so g is isolated; it tests prediction 2 and feeds the conclusion.
- Hash the same at the start and the end.
