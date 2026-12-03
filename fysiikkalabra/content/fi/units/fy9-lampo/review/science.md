VERDICT: PASS
CONTENT-HASH: 11b805acc7f8df40

## Blocking
(none)

## Polish
- s8 b, Periaate: "vesi ei voi jäähtyä alle 0 °C:n" holds only if no water freezes. It holds here (Q1 = 3,78 kJ < 20,1 kJ, argued in c-kohta). Suggest adding "eikä vettä jäädy".
- s6 c: the question says "siirtyi ilmaan", but the answer also counts conduction to the hub and wheel. Suggest "ympäristöön".
- s6 b: "noin 150 °C:seen" assumes a start at about 20 °C, which is not given.
- s6 d: engine braking is put down to friction alone, but with the throttle closed much of it is pumping work. Suggest "kitka ja kaasunvaihtotyö".
- s3 c/d: "kiehuva vesi on aina 100 °C:ssa" should say "normaalipaineessa". "Muutama prosentti suurimmasta tehosta" is 7 %.
- s2 a: 25 °C + 81,6 K ≈ 107 °C, not "noin 105 °C".

## Checked
- Hash 11b805acc7f8df40 at the start and at the end.
- One script recomputed every number from the task text with my own formulas, beside answers.py. Everything agrees:
  - s1: 21,88 GJ; 17,37 h (vähintään values rounded up); 82/16/2 %; 2,7 h and 14,3 h.
  - s2: 81,6 K; 1,667 kW; 35,8 %; 33,5 kg.
  - s3: least-squares k = 0,1326 g/W, r = 2,263 MJ/kg, P_h = 68,9 W. The read points lie within 0,3 g of the line and give 2,256 MJ/kg and 69,9 W. The single-run result 2,542 MJ/kg is 12,5 % too high.
  - s4: 3,06 MJ.
  - s5: 370,8 and 333,0 kJ/kg. The cup gives energy (21,0 → 14,3 °C), so leaving it out lowers s; the argument holds.
  - s6: 31,5 K; 133,7 K; 40,2 %; 7,5 and 3,0 kW.
  - s7: 0,222 K/s; 900 J/(kg·K); 360 s (358 s with 896).
  - s8: 53,88 kJ; 20,11 kJ; 0,1011 kg; the distractors 0,0602 and 0,0898 kg; 33 % and 37 %.
- s8 a, the re-broken Sijoitus: same terms, same order, result 53 880 J.
- fy3-6 heating_line draws (0 s; 20 °C)–(180 s; 60 °C), as s7 reads it.
- s8 c follows the guardrail's boundary cases.
- Rubric points add up (s3 = 20), and no criterion asks more than its task gives.
- Significant figures are sound, scope is FY1–FY4, and there is no "lämmöksi".
- Every task's source_note marks its data as an invented example.
