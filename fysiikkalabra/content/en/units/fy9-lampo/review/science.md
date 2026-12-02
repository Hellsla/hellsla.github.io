VERDICT: PASS
CONTENT-HASH: f601a77c04af2a8d

This is a round 3 full review of the unit texts and the Sovella set (en). The round 2 blocking item is fixed.

## Blocking

None.

## Polish

1. s3 d model answer and the s3 figure: they use $P_\text{h}$, but English defines no such symbol (elsewhere it is $P_\text{loss}$).
2. s7 d, hint 2: it says "resistor", but the task says "element".
3. s8 d, calculation criterion: the second line writes $m_\text{i} = 0.150 - 0.0489$. It should be $m_\text{left}$, as in the solution.
4. s8 b reasonableness: "would raise the temperature of all the water by only 24 K" is circular. Only the comparison with $53.9\,\text{kJ}$ is needed.

## Checked

- s8 c model answer and criterion 3 (the changed text). The physics is now right. Below $0\,{}^\circ\text{C}$ no liquid can stay, so all the water would have to freeze. Cooling the water to $0\,{}^\circ\text{C}$ alone already gives $20.1\,\text{kJ}$, which is more than the $3.78\,\text{kJ}$ the ice can take before it reaches $0\,{}^\circ\text{C}$, so the ice reaches $0\,{}^\circ\text{C}$ and water is left. The false "the water only gives out energy" argument is gone. Criterion 3 matches the model answer and asks only what the task gives. Part c has 4 points (1+1+1+1).
- I recomputed every answer in one script with my own formulas from the task data, and also ran answers.py. Results: s1 21.88 GJ and 17.37 h; s2 81.6 K, 1.67 kW, 35.8 % and 33.5 kg; s3 least-squares slope 0.1326 g/W, r = 2.26 MJ/kg, intercept 68.9 W, one-run value 2.54 MJ/kg; s5 370.8 and 333.0 kJ/kg; s6 31.5 K, 133.7 K, 7.52 kW and 40.2 %; s7 0.222 K/s, 900 J/(kg·K) and 360 s; s8 53.88 kJ, 20.11 kJ, 0.0489 kg melted, 0.1011 kg left, and the wrong-path value 0.0898 kg. These agree with tasks.json and the solutions.
- inquiry.json numerics and every mistake value, recomputed: aineisto 2083 (1250, 20833, 129.6); amme 13.79 (11.76, 10.81, 464); juhlajaat 2.027 (12.78, 2.24, 2.164); masto 180 mm (0, 1073, 90); katko 0.886 K (0.000246, 0.454, 886); tarkistus-2 3.88 kg (0.573, 0.00108, 0.0647); lt-5 8.4 kJ, 33.4 kJ and 25 g. Every choice task has exactly one correct option, and its feedback is right.
- In unit.md the formulas and their conditions are correct, and the heating-curve figure is to scale (21, 355 and 774 kJ).
- The rubric points add up for every part of s8. The scope is FY3.
- The hash was the same at the start and at the end (f601a77c04af2a8d).
