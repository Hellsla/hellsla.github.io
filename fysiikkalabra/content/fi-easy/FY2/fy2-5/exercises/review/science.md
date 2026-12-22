VERDICT: PASS
CONTENT-HASH: 86f7d1dbadcfe8ae
SCOPE: delta added-exercise from b8b4d9fcc99f9088 base 16be6589b711

## Blocking

## Polish

## Checked
- Hash 86f7d1dbadcfe8ae at the start and the end (`--exercises --lang fi-easy`).
- Delta only: fy2-5-L1-10 (added). Round 1 blocking item fixed: the solution now ends with a Järkevyys step that checks against the lesson's energy ladder (about 1,6 GJ per tank) and against a range of about 800 km at 6 l/100 km (50 l gives 833 km). That is a real check.
- Round 1 polish fixed: the correct-option feedback now says "noin 1500 MJ" (38 kg · 40 MJ/kg = 1520 MJ) and has no typo. The 500 l feedback says "yli kolmen öljytynnyrin verran" (500 : 159 = 3,1), which is correct.
- Recomputed in one script with E = HρV: 43,4 · 0,75 · 50 = 1627,5 MJ, so the order of magnitude is 10^3 MJ. The extremes 40 l and 0,72 kg/l give 1250 MJ, and 60 l and 0,78 kg/l give 2031 MJ. Both are also 10^3.
- Distractors: 5 l gives 163 MJ (10^2), 500 l gives 1,6·10^4 MJ (10^4), and the mass in grams gives 1,6·10^6 MJ (10^6). Exactly one option is correct, and each feedback names its own error.
- answers.py runs and its decade asserts hold. The physics (E = Hm, with m = ρV from FY1) stays inside FY2. H = 43,4 MJ/kg (MAFY) differs from the table's 43 only by rounding (P9).
