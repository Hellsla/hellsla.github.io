VERDICT: PASS
CONTENT-HASH: 3267887ee9b98670

## Blocking
(none)

## Polish
- s8 b, Periaate: "Jos jäätä on jäljellä, vesi ei voi jäähtyä alle 0 °C:n, joten luovutettava energia on enintään c m ΔT" leaves out one case. The rule holds only if no water freezes, and unit.md itself says very cold ice can freeze water. Here it holds because Q1 = 3,78 kJ < 20,1 kJ. Suggest adding "eikä vettä jäädy". Not a wrong answer, because c-kohta argues the point later.
- s6 c: the question says "siirtyi ilmaan", but the rubric and the solution also accept conduction through the hub and wheel, which is not to air. Suggest "siirtyi levyistä pois (ympäristöön)".
- s6 b, Järkevyys: "kuumenisivat noin 150 °C:seen" assumes a starting temperature of about 20 °C, which is not given. Suggest saying so.
- s6 d: engine braking is put down to engine friction alone. In a petrol engine with the throttle closed, much of the effect is pumping losses (work done on the intake and exhaust gases), and part of the energy leaves with the exhaust. Suggest "moottorin kitka ja kaasunvaihtotyö". The conclusion does not change.
- s3 c/d: "kiehuva vesi on aina 100 °C:ssa" should add "normaalipaineessa".

## Checked
- Content hash 3267887ee9b98670 at the start and at the end.
- One script recomputed every number of s1–s8 from the task text with my own formulas, side by side with the output of answers.py. Everything agrees:
  - s1: 21,88 GJ; 17,37 h; shares 82/16/2 %; 2,7 h and 14 h.
  - s2: 81,6 K; 1,667 kW; 35,8 %; 33 kg of wood.
  - s3: least-squares fit k = 0,1326 g/W, r = 2,26 MJ/kg, P_h = 69 W. The two read line points (100; 4,0) and (1100; 137,0) match the line to within 0,3 g. Results from them: 2,256 MJ/kg and 69,9 W. The accepted ranges 0,128–0,138 g/W, 2,2–2,3 MJ/kg and 50–90 W are consistent. The single-run result 2,54 MJ/kg is 12,5–13 % too high.
  - s4: 3,06 MJ per cm of ice per m².
  - s5: 370,8 and 333,0 kJ/kg; 1890 J is 8,8 % of the energy the water gives.
  - s6: 31,5 K; 133,7 K; 40,2 %; 7,5 kW into the discs and 3,0 kW out.
  - s7: 0,222 K/s; 900 J/(kg·K); 360 s (358 s with the table value).
  - s8: 53,88 kJ; 20,11 kJ; 0,1011 kg left. The listed wrong answers 0,0602 and 0,0898 kg are right. The shares 33 % and 37 % and their explanation are right.
- s5 b, the cup argument: the cup goes from 21,0 to 14,3 °C, so it gives energy to the ice. Leaving it out makes s too small, so the argument is correct.
- s8 c: the 0 °C reasoning (Qv > Q1, Qv < Qa) is correct, and the reason given for ruling out total freezing is correct.
- Rubric points add up in every part (s3 = 20). Every criterion asks only what its part asks.
- Significant figures and rounding reasons are right.
- Scope stays within FY2–FY4.
- g = 9,81 m/s². "lämmöksi" is never used for an energy conversion.
- unit.md and inquiry.json:
  - The kayra figure is to scale (21, 355 and 774 kJ; −10 and 100 °C).
  - Every inquiry numeric answer and mistake value was recomputed (amme, juhlajaat, masto, katko, tarkistus-2, aineisto).
  - Every inquiry choice has exactly one correct option.
- Not verified: the values of figure fy3-6/heating-line, (0 s; 20 °C) and (180 s; 60 °C), were taken from the packet. No capture was listed.
