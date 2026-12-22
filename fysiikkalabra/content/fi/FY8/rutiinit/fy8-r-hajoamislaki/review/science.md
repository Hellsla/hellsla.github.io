VERDICT: PASS
CONTENT-HASH: 374411e4212eb435

## Blocking

None.

## Polish

- fi-easy, `aktiivisuus`, Periaate: "Jokainen fluori-18-ydin hajoaa yhtä todennäköisesti" leaves out "aikayksikössä" / "samassa ajassa", which fi and en have. The conclusion (constant halving time) rests on that. Suggested: "… hajoaa samassa ajassa yhtä todennäköisesti".
- Context `odotus`: t runs to 360 min, so the patient's syringe can be six hours old. Possible, but unusual.

## Checked

- 8 hand tests recomputed with my own code (Decimal, half-up): all match.
- All 600 rows recomputed: every answer, sn and error value matches. Smallest gap between an error value and the answer: 5.4 % (`aika-lineaarinen`).
- Error models: base e without ln 2; exponent T/t; linear fall at the rate of the first half-life; inverted ratio. Each feedback describes what produces the value.
- Picture, measured in pixels: 480 MBq at 0; 239.5 at 110 min, 119.7 at 220, 59.9 at 330. A0 = 480 MBq and T½ = 110 min are readable: 240 MBq is a grid line and 110 min lies midway between two. No half-life or answer is marked. The alt text agrees.
- Reasonableness holds in every row: A < 240 MBq, t > 110 min. F-18's half-life of 110 min is right.
- Units, formula and symbols agree with chapter fy8-9. fi, en and fi-easy have the same physics.
- `rutiini.py check` ok for this template; `physics_phrases.py`: 0 sentences.
