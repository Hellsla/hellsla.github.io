VERDICT: FAIL
CONTENT-HASH: 08d5afc8267e6151

## Blocking
1. **A, quantitative/real-world claim (s6 b, Reasonableness).** "Without cooling the discs would heat to about $150\,{}^\circ\text{C}$, which is possible but already near the upper end of the normal operating range of an ordinary brake." This is wrong: car brake discs normally run at roughly 100–350 °C, and fade starts only at several hundred degrees. 150 °C is low-to-mid range. The sentence gives a wrong picture of magnitudes, and it weakens the point of part d. Fix: say that 150 °C is a normal brake temperature, and that a longer or steeper descent with real cooling limits is what causes overheating (or simply drop the comparison).

## Polish
- s6 d: The model answer and the 2-point criterion name only "the friction of the engine" as the engine-braking mechanism. In most engines, pumping and compression work against the closed throttle is a large part of it, and some of the energy leaves with the gas flow and exhaust, not only through the cooling system. Add to `Hyväksytään myös` that pumping or compression work is accepted, so that a correct answer is not marked down.
- s3 d: The model answer writes $P_\text{h}$ in $\tfrac{P}{P - P_\text{h}}$, but everywhere else it is $P_\text{loss}$ (the figure also labels $P_\text{h}$). Use one symbol.
- s8 d, Reasonableness: "33 % … 37 % … the shares are of the same size because part of the energy went to warming the ice" reads as a contradiction. Warming the ice is the reason the shares *differ*.
- s7: The chapter is named "Heating and cooling of a substance", but elsewhere it is "Heating and cooling of matter".

## Checked
- I recomputed every answer in one script from the task data with my own formulas and compared it with answers.py and the solutions: s1 (54 000 kg; 3.39/18.0/0.454 GJ; 21.9 GJ; 17.4 h; shares 82/16/2 %; 2.7 h and 14.3 h), s2 (81.6 K, 1.67 kW, 35.8 %, 33.5 kg of wood), s3 (least squares k = 0.1326 g/W, r = 2.26 MJ/kg, intercept 69 W; read line points 4.1 g and 136.7 g agree; one run 2.54 MJ/kg, +13 %), s4 (3.06 MJ per cm·m²), s5 (21 537 J, 2996 J, 371 and 333 kJ/kg, 431 for the listed mistake), s6 (31.5 K, 133.7 K, 1.805 MJ, 40.2 %, 240 s, 7.5 and 3 kW), s7 (0.222 K/s, 900 J/(kg·K), 360 s and 358 s; checked against the fy3-6/heating-line catalog points), s8 (53.9, 20.1 kJ, 0.0489 and 0.101 kg, 0.0898 for the listed mistake). All agree, tolerances included.
- Inquiry: every numeric answer and mistake value (aineisto against the fy3-7/melting-curve points, bath, drinks, mast, power cut, gutter); every choice's correct option and its feedback; lt-5 (8.4 kJ, 25 g); tarkistus-3 (17 kJ ≈ 80 K of water).
- Theory: the heating-curve SVG is to scale (21, 355 and 774 kJ; −10/0/100 °C); the conditions of $Q = cm\Delta T$, $\Delta U = Q + W$, the change of state, expansion and $P = UA\Delta T$ are stated; the ice/water boundary cases use "at least 0 °C"; heat is never something a body has.
- Rubric points add up per part; criteria match the tasks; scope is FY2–FY4 material only; significant-figure reasons hold; all data are marked as invented.
