VERDICT: PASS
CONTENT-HASH: 4c63c6d4de31e665
SCOPE: delta added-exercise from 742c0b0431692fe6 base 16be6589b711

## Blocking

## Polish
- solutions.md fy2-8-L2-12 Periaate — "Kattila muuttaa vain osan siitä lämmöksi" should read "osan siitä talon lämmitykseen käytettäväksi lämpöenergiaksi" (the guardrail's FY2 wording "lämpöenergia"; C).
- fy2-8-L2-12 — the task uses only the efficiency and E = Hm (chapters *Hyötysuhde*, *Polttoaineet*) and nothing of this chapter's emission model. One more line, e.g. the CO₂ of that gas with $55\,\text{g/MJ}$ as in L1-09, would tie it to the chapter (pedagogy's call).
- Earlier items outside this delta (L2-10 a) near tie, "kasvihuonekaasupäästöt", L3-06 d), L1-09, L2-09) are unchanged.

## Checked
- Hash 4c63c6d4de31e665 at the start and at the end.
- Delta only: fy2-8-L2-12 added.
- The model: η = E_hyöty/E, then E = Hm, then m = E_hyöty/(ηH). The solution starts from the basic laws and solves symbolically before substituting. H = 47 MJ/kg is MAFY's, the same as L1-09.
- One script: 72 000 MJ / 0,90 / 47 = 1702 kg → 10^3 kg. The extremes 15 000/0,95 and 25 000/0,85 give 1209 and 2253 kg, the same decade.
- Options: one month → 142 kg → 10^2; 36 MJ/kWh → 1,7·10^4 → 10^4; 3600 MJ/kWh → 1,7·10^6 → 10^6. Exactly one option is correct, and each feedback is right.
- Reasons: ηE/H = 1379 kg, 64 800 MJ, of which 58 320 MJ = 16 200 kWh is useful (< 20 000); 50 kg → 587,5 kWh = 2,9 %; H·E has the unit MJ²/kg. All right, and exactly one reason is correct.
- Järkevyys 47/3,6 = 13 kWh/kg is right.
- answers.py block matches (reference and wrong-option decades asserted).
