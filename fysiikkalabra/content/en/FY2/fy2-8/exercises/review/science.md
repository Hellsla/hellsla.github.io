VERDICT: PASS
CONTENT-HASH: 4d96bc9451ea1719
SCOPE: delta added-exercise from f18ad31f04525905 base 16be6589b711

## Blocking

## Polish
- content/en/FY2/fy2-8/exercises/solutions.md (fy2-8-L2-12 Reasonableness) — "one kilogram of gas gives about 13 kWh … so about a thousand kilograms are needed": 20 000 kWh / 13 kWh/kg ≈ 1500 kg before losses. — Say "about one and a half thousand kilograms" (C; the order of magnitude is right).

## Checked
- Hash 4d96bc9451ea1719 at the start and the end. Delta judged: fy2-8-L2-12 only.
- Recomputed with m = E_useful/(ηH): 20 000 kWh × 3.6 MJ / (0.90 × 47 MJ/kg) = 1702 kg; extremes 1209 and 2253 kg; all 10^3 kg; agrees with answers.py and the key.
- Distractors: one month 142 kg → 10^2; 36 MJ/kWh 1.7e4 kg → 10^4; 3600 MJ/kWh 1.7e6 kg → 10^6. Feedback correct; exactly one option correct.
- Reasons: η multiplied 1379 kg → 64 800 MJ, 90 % = 58 320 MJ = 16 200 kWh < 20 000 kWh; 50 kg → 2115 MJ = 588 kWh ≈ 3 %; m = HE gives MJ²/kg. All correct; one correct reason.
- Efficiency defined as useful share (guardrail wording kept, ≤ 100 %); H = 47 MJ/kg is MAFY's and agrees with L1-09 of the same set.
- Solution starts from η = E_useful/E and E = Hm, combines symbolically before substitution. Single-device efficiency only: FY2 scope.
