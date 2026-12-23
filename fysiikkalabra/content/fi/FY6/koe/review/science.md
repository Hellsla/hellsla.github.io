VERDICT: PASS
CONTENT-HASH: 3b0a03c88d965a02

## Blocking

## Polish
- fy6-k1 b: the intro says sources have negligible internal resistance, but the lamp goes out only because the battery's internal resistance and the wires are large compared with the meter's. The solution says "Todellisuudessa …", and the keyed option is still the only possible one; adding "Pariston sisäinen resistanssi otetaan tässä huomioon." to the item would remove the clash.
- fy6-k3 b, Kaava: $p$, $n$ and $r$ in $\Delta U = p \cdot U_R + n \cdot r$ are not named.
- fy6-k7 d, Järkevyys: "yläraja" holds for the nominal 51,2 V; a full pack (about 58 V) gives slightly more. "Arvio nimellisjännitteellä" would be exact.

## Checked
- Every number recomputed in my own script; all agree with answers.py, tasks.json and the solutions.
- k1: a–j each have exactly one correct option, and the explanations of the wrong ones are right. Checked numerically: c, d, e (2,5), f (0,40 Ω, 4,0 A), j (only 3100 W exceeds 2300 W).
- k2: 18 Ω; 8,9 and 20 Ω; 0,189 A and 2,6 V. k3: 200 Ω, 13,6 mA; (13,5 ± 0,8) mA; 136 and 74 mW, 40 and 80 %; ranges ±3 % and ±20 %.
- k4: 1,375·10⁶ V/m, 2,2·10⁻¹³ N, 40,2 km/s, 1,10·10¹⁹ 1/s, 0,207 kg, 1936 W. k5: 2,1 C, 4,76 and 3,82 J, 255 s; 3,3 and 7,5 mA; 411 and 542 s.
- k6: 2,24 mN, 5,6·10⁻⁶ N·m², 25 nC, 12 % shortfall. The induced-charge estimate 1 − 4(a/r)³ gives about 15 % at 3 cm and 6 % at 4 cm, so the data and the explanation fit.
- k7: 51,2 V, 10,24, 7,58 and 9,2 kWh; 97,7 A, 114 W; 6,4 kA; 391 A, 610 and 76 W; exact 467 A, 874 and 109 W.
- Rubrics sum to 15 or 20 per task and ask only what the task gives; other valid methods are accepted.
- Figures: circuits, polarity, LED directions, the four charging graphs and both model graphs are right. Capacitor charging stays qualitative.
- Hash the same at the start and the end.
