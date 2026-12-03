VERDICT: PASS
CONTENT-HASH: db531772cd60e8c5

## Blocking
None.

## Polish
- s6 d (solution and rubric): engine braking is put down to "the friction of the engine" alone. Most of it comes from pumping losses, and part of that energy leaves with the exhaust. The energy argument holds (C); "friction and pumping air" would be more accurate.
- s3 c reasonableness: "a few per cent of the largest power". 70 W : 1000 W = 7 %, so "under a tenth" fits better.
- s3 d and the s3 figure write the loss power as $P_\text{h}$, while the task, hints and rubric write $P_\text{loss}$. Use one symbol.
- s8 c: criterion 1 ("compares 20.1 kJ with 53.9 kJ … not all the ice melts") and the `conclusion` criterion ("justified by comparing the energies") reward the same step twice. Have the conclusion point cover only the stated final state (0 °C, ice left).
- s8 b reasonableness ("the same energy would raise the temperature of all the water by only 24 K") just restates the given data. A real check would help more.

## Checked
- Hash db531772cd60e8c5 at start and end. Every answer recomputed with an independent script; all agree with tasks.json and answers.py. s1 21.88 GJ, 17.37 h, 82/16/2 %. s2 81.6 K, 1.667 kW, 35.8 %. s3 least-squares r = 2.263 MJ/kg, intercept 68.9 W. The read line points (100; 4.0) and (1100; 137.0) lie on the fit, giving 2.256 MJ/kg and 69.9 W; single run +12.5 %. s5 370.8 and 333.0 kJ/kg. s6 31.5 K, 133.7 K, 40.2 %. s7 0.222 K/s, 900 J/(kg·K), 360 s, matching fy3-6/heating-line. s8 53.88 kJ, 20.11 kJ, 0.1011 kg left.
- Every part's criteria add up to its points. s8 final-state reasoning is right (Q1 < Qw < Q1 + Q2). The s5 b cup argument is right (the cup goes 21.0 → 14.3 °C, so the result would come out too small). The revised s3 a, s5 b/c and s6 b are correct. Scope is FY1–FY4 only, with g = 9.81 m/s².
- Inquiry numerics and distractor values recomputed. The unit.md heating curve is to scale.
