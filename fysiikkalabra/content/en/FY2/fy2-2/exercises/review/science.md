VERDICT: PASS
CONTENT-HASH: ff67e720992b63fb
SCOPE: delta added-exercise from b542695c96818401 base 16be6589b711

## Blocking

## Polish
- content/en/FY2/fy2-2/exercises/exercises.json (fy2-2-L1-12, option 10^6) — "the unit kcal was taken as one kilojoule" is right, but the closing "which already belongs to the next power of ten" could state the rule used (factor 8.4 above 3) as the correct option's feedback does (C).

## Checked
- Hash ff67e720992b63fb at the start and the end. Delta judged: fy2-2-L1-12 only.
- Recomputed in one script: 1800 / 2000 / 2500 kcal × 1000 × 4.1868 J = 7.5e6 / 8.37e6 / 1.05e7 J, all 10^7 J; agrees with answers.py and the key.
- Distractors: calorie 8.4e3 J → 10^4; kJ 2.0e6 J → 10^6; MJ 2.0e9 J → 10^9. Each feedback's error and number correct; exactly one option correct.
- 1 cal = 4.1868 J is MAFY's (international table) calorie; 1 kcal = 1000 cal right.
- "One small battery": 8.4 kJ is below the AA battery's 10 kJ the set uses in L1-05, so consistent.
- Reasonableness consistent with the set's "a day's food about 10 MJ" (L1-02). Food energy is a label value, no guardrail break (food vs fuel wording not touched).
- Solution complete; inside FY2 (joule, prefixes, conversion).
