VERDICT: PASS
CONTENT-HASH: 9e2bde152368c3b9

This is a round 4 full review of the unit texts and the Sovella set (en).

## Blocking

None.

## Polish

1. s6 d, model answer and the 2-point criterion: they name only "the friction of the engine". Pumping and compression work against the closed throttle is a large part of engine braking. Add it to `Hyväksytään myös` so that a correct answer is not marked down.
2. s3 d model answer and the s3 figure: they use $P_\text{h}$, but English uses $P_\text{loss}$ everywhere else.
3. s8 d, calculation criterion: its second line writes $m_\text{i} = 0.150 - 0.0489$. It should be $m_\text{left}$, as in the solution.
4. s7 d, hint 2: it says "resistor", but the task says "element". The s7 and s8 solutions name the chapter "Heating and cooling of a substance", but elsewhere it is "of matter".

## Checked

- s5 change, physics. The cup starts at $21.0\,{}^\circ\text{C}$ and ends at $14.3\,{}^\circ\text{C}$, so overall it gives energy to the ice. Leaving the cup out undercounts the energy, so $s$ comes out too small. It therefore cannot explain $371\,\text{kJ/kg}$. The b solution, conclusion criterion and Yleisiä virheitä all say the same thing, and it is correct. Closing the gap between $333$ and $334\,\text{kJ/kg}$ would need $C \approx 7\,\text{J/K}$. That fits "a few J/K" and answers the teacher.md extra question.
- s6 b reasonableness: "brake discs often reach several hundred degrees" is now right. The round 3 blocking item is resolved.
- s8 d reasonableness now says why the shares differ (33 % of the ice melted, 37 % of the energy), and that is correct.
- I recomputed every answer in one script from the task data with my own formulas, and also ran answers.py. The values: s1 21.88 GJ, 17.37 h, shares 82/16/2 %, 2.7 h and 14.3 h. s2 81.6 K, 1.67 kW, 35.8 %, 33 kg. s3 least-squares slope 0.1326 g/W, r = 2.26 MJ/kg, intercept 69 W, line points 4.1 and 136.7 g, one run 2.54 MJ/kg (+12–13 %). s4 3.06 MJ. s5 370.8, 333.0 and 431 kJ/kg. s6 31.5 K, 133.7 K, 40.2 %, 240 s, 7.5 and 3.0 kW. s7 0.222 K/s, 900 J/(kg·K), 360 s and 358 s. s8 53.88 kJ, 20.11 kJ, 0.0489 kg melted, 0.1011 kg left, and 0.0898 kg for the listed mistake. All agree with the tasks and solutions and fall within the tolerances.
- inquiry.json: aineisto 2083 (1250, 20833, 129.6); amme 13.79; juhlajaat 2.027; masto 180 mm; katko 0.886 K; gutter 3.88 kg; lt-3 5.2; lt-5 8.4 and 33.4 kJ, 25 g; tarkistus-3 17 kJ ≈ 80 K; virhe 167 kJ. Every choice task has exactly one correct option, and its feedback is right.
- unit.md: the formulas and their conditions are correct, and the heating curve is to scale (21, 355 and 774 kJ).
- The rubric points add up in every part. Every criterion asks only what its task gives. The scope is FY2–FY4. The data are marked as invented.
- The hash was 9e2bde152368c3b9 at the start and at the end.
