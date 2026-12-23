VERDICT: PASS
CONTENT-HASH: 8a3df9484a932074

## Blocking
None.

## Polish
- exercises.json fy7-1-L2-02, mistake 65 — the feedback says "Kentät ovat kohtisuorassa", but the task has three components of one field — "Komponentit ovat kohtisuorassa toisiaan vastaan: …".

## Checked
- Delta: only `mistakes` were added, to nine tasks (L1-02, L1-03, L1-08, L2-01, L2-02, L2-03, L2-07, L2-08, L3-01); texts, answers and tolerances are unchanged.
- The nine tasks' answers recomputed from the task texts with my own script: all agree.
- All ten mistake values recomputed from the error each feedback names: 51.19 = 53 sin 75°; 62 = 14 + 48; 12.82 = 53 cos 76°; 29.25° = atan(14/25); 65 = 12 + 5 + 48; 13 = √(12² + 5²), z left out; 231.2 = 52/cos 77°; 25.02° = atan(14/30); 36.87° = atan(15/20); 39 = 14 + 25.
- No mistake value lies near the right answer, so a correct answer never gets mistake feedback at the matching tolerance (`templates/inquiry.js`).
- L1-02, L1-08: B_h is the adjacent side to I and B_v the opposite one; the hint's question leads to the right component.
- L2-01, L2-08: the angle is from north, so the magnet's field is the opposite side; the hint is right. L2-07: 25° is the faulty result printed in the task.
- L3-01: beside the magnet's middle its field points from N towards S, here south; 39 is the sum of parallel fields, as the feedback says.
- No feedback gives the answer.
- Hash 8a3df9484a932074 at the start and the end.
