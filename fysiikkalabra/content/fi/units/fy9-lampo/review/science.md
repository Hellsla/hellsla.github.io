VERDICT: PASS
CONTENT-HASH: 88db4a810051327f

## Blocking
None.

## Polish
- unit.md, Lämpötasapaino: "Jos ei riitä, jäätä jää jäljelle ja lämpötila on tasan 0 °C" does not hold when very cold ice freezes all the water: then only ice is left and the final temperature is below 0 °C. The next sentence names the freezing but not the temperature. Suggest: "…tai kaiken veden, jolloin lopputila on alle 0 °C".
- s6 b Järkevyys: "noin 150 °C:seen" assumes a starting temperature of about 20 °C that the text never states. Say "jos levyt ovat aluksi noin 20 °C:ssa". The same sentence says "jarruihin" but quotes the energies to the discs (1,81 MJ and 0,43 MJ = 0,85 E_k). Say "levyihin".
- s6 d: engine braking is put down to "moottorin kitka" alone. In a petrol engine, most of it is pumping and compression work on the gas, and part of the energy leaves with the exhaust as well as through the cooling system. Add "kitka ja kaasun puristaminen/pumppaus" to the model answer, and add a Hyväksytään myös line so that this mechanism earns the 2 concept points.
- Notation: lt-6 and masto write ΔL, L₀, but the unit text writes l = l₀(1 + αΔT) and Δl. Pick one.

## Checked
- One script recomputes every number from the task text with my own formulas and prints it next to answers.py. All agree: s1 21,88 GJ, 17,37 h, shares 82/16/2 %, 2,69 h and 14,3 h; s2 81,6 K, 1,667 kW, 35,8 %, 33 kg of wood; s3 least squares k = 0,1326 g/W, r = 2,263 MJ/kg, P_h = 68,9 W, read line 2,256 MJ/kg and 69,9 W, the line passes through (100; 4,1) and (1100; 136,7), single run 2,542 MJ/kg (+13 %); s5 370,8 → 333,0 kJ/kg, and the mug of about 2 J/K closes the remaining 49 J; s6 31,5 K, 133,7 K, 40,2 %, 240 s, 7,5 kW and 3 kW; s7 0,222 K/s, 900 J/(kg·K), 360 s and 358 s; s8 53,88 kJ, 20,11 kJ, 0,1011 kg, wrong-path value 0,0898 kg.
- Inquiry: aineisto 2083 (figure fy3-7/melting-curve source: (0;−16), (20;0), (220;0), (300;31,9)) and its three mistake values; amme 13,79 and its mistakes 11,76, 10,81 and 464; juhlajaat 2,027 and 12,78, 2,24, 2,164; masto 180 mm and 1073; katko 0,886, 0,454, 21 K/vrk; tarkistus-2 3,88, 0,573, 0,0647; tarkistus-3 79,7 K; lt-5 8,4 kJ and 25 g. Every choice task has exactly one correct option, and the distractor feedback is right.
- Hero and figure kayra: 21, 334, 419 and 774 kJ. The x and y pixel positions match the scale.
- fy3-6/heating-line end points (0 s; 20 °C) and (180 s; 60 °C).
- Round-2 changes: the s3 a text now asks to extend the line, matching its criterion. The s5 c uncertainty criterion matches the task wording. The s5 b mug argument is correct in direction. s8 is a correct model, and its c criteria and model answer agree.
- Rubric points add up in every part. Tolerances cover the stated accepted ranges. Significant-figure reasons are sound. The physics stays within FY3 (s6 uses FY4 energy principle, listed in skills). Every data set is labelled as an invented example.
