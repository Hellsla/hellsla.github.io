VERDICT: PASS
CONTENT-HASH: d209487dc165d0df

## Blocking

## Polish
- solutions.md:240 (L2-09, Järkevyys) — the simulation values $4{,}40\,\text{V}$ and $2{,}95\,\text{V}$ hold for a transmitter coil of radius $20\,\text{mm}$, the same as the receiver; the sentence names neither the radius nor the distances. — Add "kun käämit ovat samankokoiset ($20\,\text{mm}$)" and "$3\,\text{mm}$:stä $6\,\text{mm}$:iin".
- exercises.json:118 (L2-01, mistake 0.56) — "Kierrostaajuus" is not the task's word for $f$, and 2π is plain text. — "Taajuus ja kulmataajuus ovat eri suureita", with $2\pi$ in LaTeX.
- exercises.json:337 (L3-02, mistake 3.192) — "Tämä on huippuarvo tai käyttää sitä sellaisenaan" is vague. — Say that this is the peak power; the mean power is half of it.
- solutions.md:220 (L3-05) — "$\sim \dfrac{f^2}{R}$" means "is proportional to" (carried). — Use $\propto$ or "verrannollinen".

## Checked
- All 20 new mistake values recomputed from the task data with the error each feedback names; every one matches to its rounding.
- Factor 20 instead of 10: L1-02 12,04 dB; L1-07 1,419 mW; L1-08 30,1 km; L2-02 300 km; L2-07 10 %. The feedback (20 belongs to amplitudes, 10 to powers) is right. Natural logarithm in L1-02: 13,86 dB.
- L1-03 0,004 kW is $RI = 4\,\text{V}$ divided by 1000; L1-05 138,9 % is the inverted ratio, 28 % the loss share.
- L2-01: 0,56 V without $2\pi$, 0,3519 V for one turn, 2,488 V effective value.
- L2-03: 4,452 min without the efficiency, 3,784 min with it inverted. L2-04: 6,75 is the daily difference in Wh.
- L3-02: 3,192 kW is the peak power $e_0^2/R$. L3-03: 0,49 ms ignores the joints, 0,30 ms uses $c$ in the glass. L3-05: 60 kHz follows from $P \propto f$.
- No mistake value lies inside its task's accepted tolerance, so no correct answer gets error feedback.
- L2-09: my own two-coil model gives 4,40 V at 3 mm (from lesson-answers.py) and 2,95 V at 6 mm, ratio 0,669: a drop of one third, in agreement with the 6 and 4 lines.
- Answers unchanged; 19 of the 21 numeric ones recomputed and equal. L2-06 and L3-04 are untouched by the diff and were not recomputed.
- Hash identical at start and end.
