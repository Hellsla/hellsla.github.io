VERDICT: PASS
CONTENT-HASH: see `python3 scripts/practice.py hash fy9-magnetismi-valo` (round 2, scope s10–s16 diff only)

## Blocking
None. The round-1 item (s13 "Hyväksytään myös" 0,20 T) is now "0,19 T (0,194 T)" in fi, fi-easy and en, which matches the recomputed value.

## Polish
- s11 d still gives away the finding ("suhde pienenee hieman"); "Tutki suhteita U_i/v_i. Mitä huomaat?" would let the student discover it. Not fixed in round 2, and not blocking.
- s11 and s13 still carry the `graph` tag without a graph being drawn or read. The s12 length, the s12 selector condition given in the situation, and the s12 d hint grammar were not touched in this diff; recheck them if you have time.
- s15 a hint 1 and the s16 d `experiment` criterion: the s16 d question now asks for a way to test the prediction. Confirm that the rubric awards the point for the measurement and the expected sign of the difference, not for "voi testata".
- en: the subscripts P_mek, P_sähkö and P_anto stay in Finnish (not addressed).

## Checked (round 2)
- s11 c: rubric, solution and answer tolerance now agree on 8,1 µWb (k = 0,403) in fi, fi-easy and en. The error-source example is now "käämin kehyksen pyörrevirrat" instead of the tube. The tolerance rose to 0,04 for this field.
- s13 c: hint 2 now includes the middle finger (force), and "etelänapa" replaces "eteläpuoli". Same in en and fi-easy.
- s14: "oskilloskoopin näytöltä", T = 8,00 ms, and three significant figures throughout. The solution and the rubric agree. The d question is "nollakohdan jälkeen, kun jännite on nousussa", which is unambiguous. fi-easy splits the sentences and explains peak-to-peak.
- s15: the situation now says the secondary winding and "tasasuuntausta ja tasoitusta ei oteta huomioon", and the source note says the charger is simplified. The question asks for the transformer's output power, which is consistent with the solution. The core-lamination question is added to the e question and the "vastajännite" wording is used. The en and fi-easy prose match the Finnish.
- s16 d: "Kuvaile lisäksi, miten ennusteen voi testata" is added, hint 2 no longer mentions a figure, and the tolerance rose to 0,03. The en and fi-easy versions match.
- Solutions: the long equations are split over more lines; the answer sentences cite the right given values. I found no new numeric error and no mismatch among the three languages.
