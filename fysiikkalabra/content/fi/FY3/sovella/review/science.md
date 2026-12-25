VERDICT: PASS
CONTENT-HASH: 459b4babd128610c

## Blocking
None.

## Polish
- s3 c, tick 2: a student who correctly uses the 150 bar difference must also write why gauge and absolute differences agree, which the part does not ask. Accept the correct difference, or ask for the reason.
- s2, "Hyväksytään myös", bullet 1 covers c and d but names only a d tick.

## Checked
- Delta since 9cf6be5555d69eb6: only solutions.md s3 c and d, where `\text{l/min}` became `\textsf{l}/\text{min}` (four lines). Diff read in full; tasks.json, answers.py and figures.py are unchanged.
- The unit is still litres per minute and the litre sign now matches the rest of the task. No number changed: 725 l : 20 l/min = 36 min.
- Every numeric answer recomputed again from the task data (237 W, 0,59, 119 W, 117 °C, 0,127 kg, 3,15 %, 248 kPa, 10,3 cm³, 14,7 l, 36,3 min, 89 min): all agree with answers.py.
- The polish items are carried over from the previous report; the text they concern is unchanged.
