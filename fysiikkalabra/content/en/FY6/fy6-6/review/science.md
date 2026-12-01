VERDICT: PASS
CONTENT-HASH: a9a30954b10c003e

## Blocking

## Polish
- inquiry.json:241 (johtopaatos model) — "When $R_2$ grew ... $P_2$ did not keep growing" suggests $P_2$ first rose. With the suggested rows it only falls: $9.0\,\text{W}$, $8.0\,\text{W}$, $5.76\,\text{W}$ for $R_2 = 4$, $8$ and $16\,\Omega$, because the maximum is at $R_2 = R_1$. — Write "so $P_2$ decreased (from $9.0\,\text{W}$ at $4\,\Omega$ to $5.8\,\text{W}$ at $16\,\Omega$)". This is a wording point: no wrong number is taught.
- lesson.md:183 and inquiry.json kertaus/exit — the lesson's toaster is $900\,\text{W}$, $59\,\Omega$, but the retrieval item's toaster wire and the exit ticket use $46\,\Omega$, $1150\,\text{W}$. Each is correct on its own and there is no contradiction. Using one toaster throughout would make the lesson more coherent.

## Checked
- One script recomputed every number with my own formulas and compared them with lesson-answers.py: all agree. The script covered series and parallel with $R_2 = 4/8/16\,\Omega$, $\Delta T$ per $60\,\text{s}$, the toaster ($58.8\,\Omega$, $3.91\,\text{A}$, cord $0.77\,\text{W}$, ratio $\approx 1200$), the worked example ($9.6$, $4.8\,\text{W}$, $4320\,\text{J}$, $1.2\,\text{A}$), the kettle transfer ($60\,\text{W}$, $134\,080\,\text{J}$, $37.2\,\text{min}$, and the mistakes $2235$, $77.6$, $447$), check 2 ($12.8\,\text{W}$, mistakes $1.6$ and $320$), check 1 ($1322.5\,\Omega$ and $529\,\Omega$), the exit ticket and the retrieval item.
- Figures: the bar graph ($7.75\,\text{px/W}$) and the $P(I)$ graph ($153.5\,\text{px/A}$, $5.95\,\text{px/W}$; points and curve ends) are to scale, as their labels say. The energy figure has the conventional current direction from + to −. The levelling-off figure is labelled schematic and its $T_0$ and $T_\text{final}$ levels match its labels.
- Joule's law mechanism: electrons collide with ions and electrical energy becomes internal energy, which is transferred as heat. No "into heat" wording; guardrail P1 is met.
- Stated conditions: "$RI^2$ grows with $R$" only at the same current; "$U^2 : R$" only at the same voltage; the rated power drop assumes approximately constant $R$; $Q = cm\Delta T$ with no evaporation before boiling. The sim's lossless, linear heating is stated in its model box and contrasted with the real levelling off.
- Predictions 1–2, Find the error and check 1: exactly one correct option each, and every distractor's feedback gives the right physics and numbers.
- Experiments: U, $R_1$ and the connection are locked and only $R_2$ varies. simState provides I, U1, U2, P1, P2 (koe-1) and I1, I2, P1, P2, P (koe-2). The slider ranges (2–20 Ω) contain $4$, $8$ and $16\,\Omega$.
- sim.js implements the stated model. Series and parallel wiring and the current arrowheads are correct in both layouts (checked on the 1280 px and 390 px captures). The run stops at exactly $80\,{}^\circ\text{C}$. The power bar's full scale ($72\,\text{W}$ = $12^2 : 2$) is never exceeded. The battery symbol has its long plate as +.
- The explain model answers (johtopaatos, tarkistus-3) and their criteria agree with the theory and with what the tasks give.
- Scope: within FY6 "sähköteho ja Joulen laki". It builds on FY2 power and FY3 $cm\Delta T$ without re-teaching them.
- Not checkable from my side: the "assertion removed or loosened" reason for the full review is in tests/sims, which the packet withholds. The pedagogy and CI checks should confirm that the assertions still cover P1, P2, P and the temperature rise.
