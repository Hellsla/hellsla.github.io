VERDICT: PASS
CONTENT-HASH: b7084879a8acfcb4

## Blocking
None.

## Polish
- s6 d (solution and rubric): the solution says engine braking comes from "the friction of the engine" only. Most of it comes from pumping losses, and part of that energy leaves with the exhaust. The energy argument still holds (C). "Friction and pumping air" would be more accurate.
- s3 c reasonableness says the loss is "a few per cent of the largest power". 70 W : 1000 W = 7 %, so "under a tenth" fits better.
- s3 d and the s3 figure call the loss power $P_\text{h}$. The task, hints and rubric call it $P_\text{loss}$. Use one symbol.
- s7 b solution: $(900-896)/896 = 0.45\,\%$, but the solution writes $\approx 0.004 = 0.4\,\%$. "Under 1 %" or "about 0.5 %" would be accurate. The conclusion is unaffected.
- s8 d calculation criterion: the remaining mass is labelled $m_\text{i}$, which is the symbol for the initial mass. The solution uses $m_\text{left}$; use the same symbol.
- s8 c: criterion 1 and the `conclusion` criterion both reward comparing 20.1 kJ with 53.9 kJ. The conclusion point could cover only the stated final state (0 °C, ice left).
- s8 b reasonableness ("would raise the temperature of all the water by only 24 K") only repeats the data. It is not a real check.

## Checked
- The hash was b7084879a8acfcb4 at the start and at the end. An independent numpy script recomputed every answer from the task text, and every value agrees with tasks.json and the printed output of answers.py:
  - s1: 21.88 GJ, 17.37 h; stage shares 82.4/15.5/2.1 %; 2.69 h and 14.3 h; 6080 kWh.
  - s2: 81.6 K, 1.667 kW, 35.8 %; 33.5 kg of wood.
  - s3: the least-squares fit gives $r$ = 2.263 MJ/kg with the intercept at 68.9 W. The line points (100; 4.1) and (1100; 136.7) round to the values read. The read slope gives 2.256 MJ/kg and 69.9 W. The single run is 2.54 MJ/kg, and 600/530 = 1.13.
  - s4: 3.06 MJ per cm per m².
  - s5: 370.8 and 333.0 kJ/kg; 431 kJ/kg without the meltwater term.
  - s6: 31.5 K; 3.924 MJ, 1.80 MJ, 1.805 MJ, 133.7 K; 40.2 %; 240 s, 7.5 kW and 3.0 kW.
  - s7: 0.222 K/s, 900 J/(kg·K), 360 s; 358 s with the aluminium value.
  - s8: 3.78 + 50.1 = 53.88 kJ, 20.11 kJ, 0.0489 kg melted, 0.1011 kg left; 0.0898 kg if the warming of the ice is forgotten.
- s8 a after the line re-break: the same terms, units and order, and 3780 J + 50 100 J = 53 880 J is correct.
- The s8 final state is right: $Q_1 < Q_\text{w} < Q_1 + Q_2$ gives 0 °C with ice left. The s5 b cup argument is right: the cup cools from 21.0 to 14.3 °C, so leaving it out would make the result too small.
- In the physics of s4 a, b and c, the density maximum at about 4 °C, the conduction limiting the ice growth and snow acting as an insulator are all correct.
- Every part's criteria add up to its points. Every distractor in the common-mistakes lists is a real error with the right number. The scope is FY1–FY4, with $g = 9.81\,\text{m/s}^2$.
