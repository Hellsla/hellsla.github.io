VERDICT: PASS
CONTENT-HASH: 082fc37186a984ba

## Blocking
None.

## Polish
- s6 d (solution and rubric criterion 1): engine braking is put down to "moottorin kitka" alone. In a petrol engine with a closed throttle, most of the braking comes from pumping losses (work done on the air), plus friction. This is a C-level simplification and leaves the energy chain right. "moottorin kitka ja ilman pumppaaminen" would be more accurate, and a student who names pumping should get the point.
- s6 b Järkevyys: "noin 150 °C … jo lähellä lämpötilaa, jossa tavallinen jarru vielä toimii hyvin" suggests that brakes fade at about 150 °C. Discs normally run far hotter before fade begins. Suggest: "se on vielä tavallisen jarrun toiminta-alueella."
- unit.json key concept *lämpötasapaino*: "Luovutettu lämpö on yhtä suuri kuin vastaanotettu" describes energy conservation during the exchange, not the equilibrium state. Adding "eristetyssä systeemissä" would match unit.md.

## Checked
I read the whole unit (unit.md, inquiry.json, teacher.md, tasks.json, solutions.md, answers.py, figures.py). The hash was the same at the start and at the end. One independent script (75 values, my own formulas) agrees with every answer, every intermediate value and every mistake value, within rounding:
- kayra figure: 21, 334 and 419 kJ; the pixel positions 105, 247.5, 426 and 284 fit the axes, so the figure is to scale.
- lt-1…lt-6: in each, exactly one option is correct and the distractor feedback is right (8.4 kJ, about 25 g, ratio 5.2).
- aineisto (fy3-7/melting-curve: (0; −16), (20; 0), (220; 0), (300; 31.9)): 2083, 333 kJ/kg, 4.2 kJ/(kg·K); mistakes 1250, 20 833, 129.6.
- amme 13.79 kg; juhlajaat 2.027 kg; masto 180 mm; katko 0.886 K. All their mistake values are right.
- tarkistus-2 3.88 kg; tarkistus-3: 17 kJ is equivalent to about 80 K of water warming.
- s1: 54 000 kg, 21.88 GJ, 17.37 h, shares 82/16/2 %, 2.7 h and 14 h.
- s2: 81.6 K, 1.67 kW, 35.8 %, 33 kg of wood.
- s3: the least-squares fit gives r = 2.263 MJ/kg and P_h = 68.9 W. The line passes (100; 4.1) and (1100; 136.7), so the read points are fair. Hand values 2.256 MJ/kg, 69.9 W; one-run value 2.54 MJ/kg (+13 %).
- s4: 3.06 MJ per cm per m².
- s5: 370.8 → 333.0 kJ/kg. The mug argument has the right sign.
- s6: 31.5 K, 133.7 K, 40.2 %, 240 s, 7.5 kW and 3 kW.
- s7 (fy3-6/heating-line): 0.222 K/s, 900 J/(kg·K) (0.4 % from 896), 360 s and 358 s.
- s8: 53.88 kJ, 20.11 kJ, 0.1011 kg remain; the wrong value is 0.0898 kg.

The physics is right throughout:
- Definitions: temperature, internal energy and heat are kept apart.
- Conditions are stated for Q = cmΔT (no phase change), phase changes (constant pressure), the expansion formulas (≤ 100 K, water's 4 °C maximum), P = UAΔT (steady temperatures) and ΔU = Q + W (sign convention, no change in kinetic or potential energy).
- Ice–water logic: compare the energies first, and the temperature is 0 °C while both phases are present.

Rubric points add up in every part. The totals are 15, 15, 20, 15, 15, 15, 14 and 16. Each criterion asks only what its task gives. "Hyväksytään myös" covers the other methods. Every source is labelled an invented example, and no data is passed off as measured. Significant figures and their reasons are right. The scope is the FY3 heat chapters plus the FY2 and FY4 energy chapters, which suits FY9 revision. No "lämmöksi" or "liikekitka" phrasing appears.
