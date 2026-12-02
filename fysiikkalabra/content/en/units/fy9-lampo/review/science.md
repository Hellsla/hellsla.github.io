VERDICT: FAIL
CONTENT-HASH: c012f8b8e54f08cd

This is a round 2 full review of the unit texts and the Sovella set (en). Round 1 changes: the s3 a text, the s5 c text, the s5 b cup argument and the s6 b reasonableness (150 °C) are correct. The new s8 has one error.

## Blocking

1. **A (causality, guardrail "freezing releases energy").** s8 c, model answer: "if it were lower, some water would have to freeze, but the water only gives out energy." Freezing *is* giving out energy, so this argument is false. It also suggests that freezing would need energy. Rubric criterion 3 repeats the weak half ("some water would have to freeze"). Below $0\,{}^\circ\text{C}$ no liquid water can stay in balance, so *all* of it would have to freeze. Suggested model text: "…if it were lower, all the water would have to freeze. The water's $20.1\,\text{kJ}$ is more than the $3.78\,\text{kJ}$ that warms the ice to $0\,{}^\circ\text{C}$, so the ice reaches $0\,{}^\circ\text{C}$ and water is left." Change criterion 3 to match: "…if it were lower, all the water would have to freeze."

## Polish

1. s3 d model answer: it writes $P - P_\text{h}$, but $P_\text{h}$ is never defined in English (elsewhere it is $P_\text{loss}$). The s3 figure label also says $P_\text{h}$.
2. s7 d, hint 2: it says "resistor", but the task says "element".
3. s8 d, calculation criterion: the second line writes $m_\text{i} = 0.150 - 0.0489$. It should be $m_\text{left}$, as in the solution.
4. s8 b reasonableness: "would raise the temperature of all the water by only 24 K" is circular and says nothing. Only the comparison with $53.9\,\text{kJ}$ is needed.

## Checked

- I recomputed every answer and quoted number with my own script, from the task data: s1 21.9 GJ, 17.4 h, shares 82/16/2 %, 2.7 h and 14.3 h; s2 81.6 K, 1.67 kW, 35.8 %, 33 kg of wood; s3 least squares k = 0.1326 g/W, 69 W, r = 2.26 MJ/kg; the read-off points (100; 4.0) and (1100; 137.0) lie on the fitted line within 0.3 g, and the one-point result is 2.54 MJ/kg (about 13 % too high); s5 370.8 and 333.0 kJ/kg, a 38 kJ/kg difference; s6 31.5 K, 133.7 K, 40.2 %, 7.5 kW and 3.0 kW over 240 s; s7 0.222 K/s, 900 J/(kg·K), 360 s and 358 s; s8 53.88 kJ, 20.11 kJ, 0.0489 kg melted, 0.1011 kg left, 33 % vs 37 %, and the wrong-path 0.0898 kg. All agree with answers.py and tasks.json.
- In inquiry.json I recomputed every numeric answer and every mistake value (aineisto, amme, juhlajaat, masto, katko, tarkistus-2/3, lt-5) and checked the correct option of every choice. All are right. I checked the heating-curve SVG (kayra) to scale: 21, 355 and 774 kJ, and −10, 0 and 100 °C on the axes.
- The s5 b cup argument is correct. The cup cools with the water and gives energy to the ice, so leaving it out makes s too small.
- The rubric points add up to each part's total in s1–s8. The accepted ranges (s3 2.2–2.3 MJ/kg, 50–90 W) are consistent with fitting a line by eye.
- The scope is FY3 with FY1, FY2 and FY4 links. The unit.md formulas and their conditions are correct.
- The hash was the same at the start and at the end.
