VERDICT: PASS
CONTENT-HASH: f51b5fbd6c32e740

## Blocking

## Polish
- lesson.md:203 — "the resistor $R_1$" now refers back to the lesson's circuit without naming it. That is enough in context, but "the series resistor $R_1$ of the circuit above" would let the paragraph stand on its own. Every circuit in this lesson has $R_1$ in series with the parallel pair, so the claim is correct as written.
- The polish items from the previous report (AC remark in `siirto`, "or are they equal" in `koe-1`, the A–F scope in `ennuste-2`) still apply. None of them blocks.

## Checked
- lesson.md:94 — the added sign rule "against the current $\Delta V = +RI$" is correct and matches $\Delta V = -RI$ in the direction of the current. It agrees with the rise in the source and with the glossary's sum of potential changes.
- lesson.md:203 — the misconception paragraph no longer has numbers. Its reasoning is correct: the branch voltage is the source voltage minus the drop $R_1 I_1$, each branch current comes from the branch's own voltage, and the branch currents add up to the source current. This is consistent with the worked example ($V_B = U - R_1 I_1$, $I_3 = V_B/R_3$) and with the current law in the theory. The numbers I checked before (0.30 A wrong, 0.20 + 0.10 = 0.30 A) are gone, so nothing in the text can now disagree with lesson-answers.py.
- lesson.md:209 — the summary's new condition "in a loop with one source" is correct (B-type scope added). It agrees with the theory at line 94, where $U = R_1 I + R_2 I$ is derived for one source. "The voltage across parallel branches is the same" still holds.
- The rest of the lesson is unchanged from the version I passed at 717581791b04f4d7. CONTENT-HASH f51b5fbd6c32e740 at the start and the end.
