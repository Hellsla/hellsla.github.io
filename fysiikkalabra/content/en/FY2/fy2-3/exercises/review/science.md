VERDICT: PASS
CONTENT-HASH: 5cae09e01233f393
SCOPE: delta added-exercise from 280dc3278a9b06cd base 16be6589b711

## Blocking

## Polish
- content/en/FY2/fy2-3/exercises/solutions.md (fy2-3-L2-09 Reasonableness) — "which is why a full room warms up" is true for many people in a room, but one person's 120 W alone warms a room little. — "which is why a room full of people warms up" (C).

## Checked
- Hash 5cae09e01233f393 at the start and the end. Delta judged: fy2-3-L2-09 only.
- Recomputed in one script with P = ΔE/Δt: 8 / 10 / 12 MJ over 86 400 s = 93 / 116 / 139 W, all 10^2 W; agrees with answers.py and the key.
- Distractors: mega read as kilo 0.116 W → 10^-1; day = 10^6 s gives 10 W → 10^1; minutes 6.9e3 → 10^4. Feedback numbers and errors correct; exactly one option correct.
- Reasons: 10^7 W = 100 000 lamps of 100 W; 1e7 J / 1800 s = 5.6e3 W; product 8.6e11 J s. All correct; exactly one correct reason.
- Model condition stated in the task (steady conversion over the whole day), so the average power is ΔE/Δt over 24 h; the solution uses the same assumption.
- Level 2 fits (conversion MJ → J and day → s). Solution complete with symbols before numbers. FY2 scope.
