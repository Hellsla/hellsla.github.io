VERDICT: PASS
CONTENT-HASH: e1ef5a61fd629f76
SCOPE: delta added-exercise from c9585195d61ae4a7 base 16be6589b711

## Blocking

## Polish
- solutions.md fy2-2-L1-12 Periaate — "$E = N \cdot 1\,\text{cal}$" mixes a count with a unit as the symbol of the energy of one calorie. "$E = N \cdot 4{,}1868\,\text{J}$" or a named symbol would read more clearly (C).
- Earlier items outside this delta (L1-11 Järkevyys heat estimate, L3-05 symbol H, L1-10 thermochemical kcal) are unchanged.

## Checked
- Hash e1ef5a61fd629f76 at the start and at the end.
- Delta only: fy2-2-L1-12 added.
- One script, my own model: 2000 kcal = 2·10^6 cal; × 4,1868 J = 8,37·10^6 J → 10^7 J. The extremes 1800…2500 kcal give 7,5·10^6…1,05·10^7 J, all 10^7.
- Distractors: kcal read as cal → 8,4·10^3 J → 10^4; kcal read as kJ → 2,0·10^6 J → 10^6; kilo read as mega without the factor → 2,0·10^9 J → 10^9. Exactly one option is correct, and each feedback is right.
- The conversion factor is the MAFY value, given in the task. Consistent with the lesson's "päivän ruoka noin 10 MJ" (same decade), which the Järkevyys cites.
- Food-energy wording: "ruoasta saama energia" agrees with the guardrail (available energy, not a heating value).
- answers.py block: reference, extremes and wrong-option decades asserted. Agrees with my numbers.
