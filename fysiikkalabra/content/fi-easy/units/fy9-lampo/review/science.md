VERDICT: PASS
CONTENT-HASH: c539350356fef895

Full review, round 2 (fi-easy): unit.json, unit.md, inquiry.json, teacher.md, sovella tasks.json, solutions.md, answers.py, figures.py.

## Blocking

None.

## Polish

1. s6 d (solution and rubric criterion 1): engine braking is put down to "moottorin kitka" alone. With a closed throttle, much of it is pumping work on the intake air. This is a level-C simplification and the energy chain is still right. "moottorin kitka ja ilman pumppaaminen" would be more accurate, and naming pumping should earn the point.
2. unit.json key concept *lämpötasapaino*: "Luovutettu lämpö on yhtä suuri kuin vastaanotettu" describes the exchange, not the state. Add "eristetyssä systeemissä", as unit.md has it.
3. s2: the a Järkevyys says the surface "tuntuu kuumalta", but the d model answer says "Takan pinta on vain vähän lämmin". The physics is right in both places. One wording would remove the clash.
4. s3 b hint 1 (carried from earlier): "Kuumennin tuottaa energiaa, jonka vesi ottaa höyrystyessään" suggests that all of the heater energy goes into vaporisation. Hint 2 corrects this.

## Checked

- Hash c539350356fef895 at the start and at the end.
- One independent script (my own formulas) agrees with answers.py and every quoted number:
  - s1: 21.88 GJ, 17.37 h; shares 82/16/2 %; 2.7 h and 14 h.
  - s2: 81.6 K, 1.67 kW, 35.8 %, 33 kg.
  - s3: least-squares r = 2.263 MJ/kg and P_h = 68.9 W; line through (100; 4.1) and (1100; 136.7); read values 2.256 MJ/kg and 69.9 W; one-run value 2.54 MJ/kg (+12.5 %, ratio 1.13).
  - s4: 3.06 MJ per cm per m².
  - s5: 370.8 and 333.0 kJ/kg; mistake value 431.
  - s6: 31.5 K, 133.7 K (247 K if all of the PE went to the discs), 40.2 %, 240 s, 7.5 kW and 3.0 kW.
  - s7: 0.222 K/s, 900 J/(kg·K), 360 s and 358 s.
  - s8: 3.78 + 50.1 = 53.9 kJ; 20.1 kJ; 0.0489 kg melted and 0.101 kg left; the wrong value is 0.0898 kg.
  - Inquiry: lt-5 8.4 kJ and 25 g; aineisto 2083 J/(kg·K) with mistakes 1250, 20 833 and about 130, plus 333 kJ/kg and 4.2 kJ/(kg·K); amme 13.79 kg; juhlajaat 2.027 kg; masto 180 mm; katko 0.886 K; tarkistus-2 3.88 kg; tarkistus-3 17 kJ, about 80 K.
  - kayra figure: 21, 334 and 419 kJ, to scale.
- The round 2 changes are correct:
  - s3 a now asks for the dashed extension, and the 1-point rubric criterion matches it.
  - s5 c now asks for an uncertainty estimate, and the `uncertainty` criterion matches it.
  - s5 b mug argument has the right sign: the mug cools with the water and gives energy to the ice, so leaving it out lowers s. A styrofoam cup of a few J/K fits the teacher.md extra question (about 2 J/K explains the 1 kJ/kg left).
  - s6 b: 150 °C is plausible.
  - The new s8 is correct: energies are compared before the end state is concluded, the ice is warmed to 0 °C before it melts, and 0 °C with ice left over is justified both ways. The rubric (4+3+4+5 = 16) asks only what the task gives.
- Every part's points add up. Significant figures and their reasons are right. All data is labelled invented. The scope is FY3 heat plus FY2 and FY4 energy. Conditions are stated for Q = cmΔT, phase changes, expansion, P = UAΔT and ΔU = Q + W. There is no "lämmöksi" phrasing.
