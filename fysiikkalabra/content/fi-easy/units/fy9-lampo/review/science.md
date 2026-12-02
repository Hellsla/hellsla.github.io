VERDICT: PASS
CONTENT-HASH: 35a78b202b36cb2e

Full review, round 3 (fi-easy). Files: unit.json, unit.md, inquiry.json, teacher.md, and the sovella tasks.json, solutions.md and answers.py. The only change since round 2 (c539350356fef895, PASS) is in commit b7184d86b8: the s8 c model answer and its rubric criterion 3.

## Blocking

None.

## Polish

1. s8 c model answer: "… tarvittava $3{,}78\,\text{kJ}$, Siksi jää …" has a comma where a full stop should be. This is a typo only.
2. These items are carried from round 2 and are still open:
   - s6 d: engine braking is put down to friction alone. Adding "ja ilman pumppaaminen" would be more accurate. This is a level-C simplification.
   - unit.json *lämpötasapaino*: add "eristetyssä systeemissä".
   - s3 b hint 1: it suggests that all of the heater energy goes into vaporisation.

## Checked

- The hash was 35a78b202b36cb2e at the start and at the end.
- **The new s8 c argument is correct (A/B: none).**
  - Water and ice can be in equilibrium together only at 0 °C. A final temperature below 0 °C would mean that all of the water had frozen.
  - The model answer rules this out correctly. The water gives 20.1 kJ as it cools to 0 °C. That is more than the 3.78 kJ the ice needs to warm to 0 °C. So the ice reaches 0 °C before the water could start to freeze, and liquid water is left.
  - For comparison, freezing all of the water would release 20.1 + 66.8 = 86.9 kJ. Without melting, 20.1 kJ alone would take the ice to about +52 °C. Both show that the conclusion has a wide margin.
- **Criterion 3 matches the model answer and asks only what the task gives.** It is worth 1 point, and part c still adds up to 1+1+1+1 = 4. The other criteria and the hints agree with the new wording. "Osan vedestä pitäisi jäätyä" was weaker than the new wording and has been replaced.
- **s8 numbers.** I recomputed them in one script with my own formulas and compared them side by side with answers.py:
  - a: Q1 = 3.78 kJ, Q2 = 50.1 kJ, total 53.88 kJ
  - b: 20.112 kJ
  - d: 0.0489 kg melted and 0.1011 kg left; the mistake value is 0.0898 kg
  - Järkevyys: 33 % of the ice melted and the water gave 37 % of the energy needed. The text's reasoning for the difference is right.
  - All of these agree.
- **All other answers.py values are unchanged from round 2**, where every one was recomputed independently: s1 21.88 GJ and 17.37 h; s2 81.6 K, 1.67 kW, 35.8 % and 33.5 kg; s3 2.263/2.256 MJ/kg and 68.9/69.9 W; s4 3.06 MJ; s5 370.8 and 333.0 kJ/kg; s6 31.5 K, 133.7 K, 40.2 %, 240 s and 7.5 kW; s7 0.222 K/s, 900 J/(kg·K), 360 s and 358 s. The other texts, the inquiry, the figures and the rubrics have no changes, so the round 2 findings hold.
- **Every condition is still stated:** Q = cmΔT without a phase change, phase changes, expansion, P = UAΔT and ΔU = Q + W. There is no "lämmöksi" phrasing. The scope is FY3 plus FY2 and FY4 energy.
