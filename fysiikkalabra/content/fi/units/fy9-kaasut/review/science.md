VERDICT: PASS
CONTENT-HASH: 5b29f09c540b9f5b

## Blocking

## Polish
1. s6 b solution, Periaate: "Painoa ja kiihdyttävää voimaa vastaan levyä kannattaa vain … lepokitka" reads as if $ma$ were a force. Write it as: the static friction holds the weight and also gives the upward acceleration.
2. s6 b figure (`pane_vertical`): $\overline{F}_{\mu 0}$ still starts at the plate's top-left corner, about 75 px above the pad. Friction acts where the pad's rim touches the glass, so start it at the pad.
3. s2 b reasonableness criterion: "alle puolet polttoainetehosta, kuten lämpövoimakoneessa kuuluu" reads as a law, but combined-cycle plants go over $50\,\%$. Say "kuten pienessä moottorissa".
4. Kaava, after `W = p\Delta V`: $\Delta V$ is defined as a magnitude, yet "kaasun tekemä työ on negatiivinen" when the gas is compressed. That is correct, but add that $W_\text{k}$ is negative because $\Delta V$ then has a sign.
5. teacher.md "Kuusi kysymystä": Ennusta now opens with `ennuste-mittari` before lt-1…lt-6. The titles carry the numbers 1–6, so this is only a counting note for the teacher.

## Checked
- Round-1 blocking item is fixed. s7 d criterion 1 now has `$W_\\text{k} = Q_1 - Q_2$`, escaped correctly. No control character remains in tasks.json, inquiry.json or exit-ticket.json (parsed and scanned). The lt-6 feedback now uses $W_\text{k}$. "kelviniä" in s3 d is correct.
- The $W$/$W_\text{k}$ notation agrees everywhere I looked: Kaava, map ($\Delta U = Q + W$, $\eta = W/Q_1$ with the MAFY note), derivation, pysähdy, kone figure, inquiry (tyo, manta), s4, s7 a/d and s9.
- My own script (scratchpad `rc.py`) recomputed every number and printed it beside `answers.py`. All agree:
  - tyre 286/185 kPa, distractor 199; aineisto 0,0602 mol and every mistake value
  - luukku 17,7 kN (54,0; 29,4; 1,8); pumppu 151,5 (252,5; 40,4; 353,5); pallo 832 kg (87 942; 28 701); mäntä 750 J; 58,3 kW; kaivo 10,3 m; 114 kPa
  - s1: 562 kPa, 21,19/25,0/3,81 kJ, 650 kPa, 501 kPa, 0,42 m
  - s2: 2183 mol, 34,9 kg, 485/174,6 kW, 84 %
  - s3: LSQ $k$ = 0,1351, θ₀ = −279 °C. A brute-force search over every ±0,3 ml bar gives the extreme lines −264,5/−294,4 °C. Also 1,65/1,68 mmol and the 11 K shift.
  - s4: 6,0 % < 8,3 %; s5: 25,45, 26,7, 26,6, 17,2 g/mol, 3,74 g; s6: 11,2/18,7/37,4 kPa, safety factors 5,4/3,2/1,6
  - s7: 37,2 %, 2700 MW, 64,8 GWh, 2,33·10¹⁴ J, 11,3 K (18 K distractor), ratio 0,50, 14 TWh
  - s8: 60 %, −273,15 °C, 63,3 kPa; s9: 1850 J, 0,1026 mol, 1173 K
- s9 holds for air: $\tfrac52 nR\Delta T$ = 1875 J and $Q_p$ ≈ 2625 J, against the given 1850 J and 2600 J.
- Each choice task has exactly one correct option, and every distractor's feedback is right.
- Tolerances admit the rounded answers. Rubric points add to the part points, and `practice.py check` is OK (135 points).
- s5 b error directions (warm air, leak, bottle volume) are right. s3 d is correct: the syringe reading alone stays ∝ T.
- Scope stays within FY1/FY3/FY4. The force diagrams of s6 a/b show the right forces and directions.
- Hash 5b29f09c540b9f5b at the start and the end.

## Scores
Physics 5/5 · Numbers 5/5 · Consistency 5/5 · Assessment 5/5
