VERDICT: PASS
CONTENT-HASH: 2676589cf312b49b
SCOPE: delta added-exercise from 33cd8c4bcb59ab68 base 16be6589b711

## Blocking

## Polish
- exercises.json:489 — "$m = 1{,}7\cdot10^{3}\,\text{kg}$, noin puolitoista tonnia": 1,7 t is not one and a half tonnes. — Write "noin $1{,}7$ tonnia".
- exercises.json:498 — "$1{,}7\cdot10^{6}\,\text{kg}$, tuhat tonnia" is in fact 1700 t. — Write "noin $1700$ tonnia".

## Checked
- Hash 2676589cf312b49b at the start and the end (`--exercises --lang fi-easy`).
- Delta only: fy2-8-L2-12 (new).
- Recomputed in one script with my own m = E_hyöty/(ηH): 72 000 MJ / (0,90 · 47 MJ/kg) = 1702 kg, so the order of magnitude is 10^3 kg. The extremes (15 000…25 000 kWh, η 0,85…0,95) give 1209…2253 kg, also 10^3.
- Distractors: one month gives 142 kg → 10^2; 36 MJ/kWh gives 1,70·10^4 kg → 10^4; 3600 MJ/kWh gives 1,70·10^6 kg → 10^6. Exactly one option is correct.
- Reasons: η multiplied instead of divided gives 1379 kg, and the heat from it is 58 320 MJ = 16 200 kWh < 20 000 kWh. 50 kg of gas gives 588 kWh of heat, 2,9 %. m = HE has the unit MJ²/kg. Each feedback is right.
- The solution derives from η = E_hyöty/E and E = Hm to m = E_hyöty/(ηH) before substituting. 47/3,6 = 13 kWh/kg. H = 47 MJ/kg (MAFY) differs from the 48 MJ/kg in fy2-5 only by rounding (P9).
- Scope: E = Hm and efficiency are FY2, and there is no FY3 content.
