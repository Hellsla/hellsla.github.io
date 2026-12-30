VERDICT: PASS
CONTENT-HASH: c71acd8ce1026d4f

## Blocking
None.

## Polish
- tasks.json, s2 d: the answer `value` is still 0.031; 0.03152 rounds to 0.032, as the solution now says. It is not wrong for marking (10 % tolerance, 0.0279–0.0341, and no answer field is shown for so wide a tolerance), but 0.032 would make the two agree. The same in all three languages.
- s3 c, tick 2: the reason why gauge and absolute differences agree is not asked in the part. Accept the correct 150 bar difference, or ask for the reason.
- s2, "Hyväksytään myös", bullet 1 covers c and d but names only a d tick.

## Checked
- Delta since the last PASS (459b4babd128610c, which is the hash of the committed version): one line, solutions.md s2 d, Substitution, result 0.031 → 0.032. Diff read in full; tasks.json, answers.py and figures.py are unchanged.
- Recomputed: 4190 · 17 / 2.26·10^6 = 0.03152, which rounds to 0.032. The new value is right and the old one was a rounding error. answers.py gives 0.0315.
- What the line touches in s2 d still agrees: "about 3 %", the tick's 0.03, about 40 g (43 g), 2.4 mol and about 70 l of steam (74 l). With r = 2.21·10^6 J/kg the fraction is 0.0322, so "the results do not change" holds.
- With 116–118 °C, which the solution accepts, the fraction is 0.030–0.033, inside the tolerance.
- s2 a and c, the inputs of d, recomputed: 117.0 °C and 0.127 kg.
- The other tasks are unchanged and were not reviewed again; the other Polish items are carried over from the previous report.
