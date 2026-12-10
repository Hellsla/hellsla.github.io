VERDICT: PASS
CONTENT-HASH: 49df6a58b4ea100d
SCOPE: delta added-exercise from fdb80f05d22b84c9 base 16be6589b711

## Blocking

## Polish
- solutions.md (fy2-7-L2-11, Järkevyys) — "vuodessa tarvitaan kymmeniä gigajoulea": 1,6·10^10 J is 16 GJ, and the range is 7,9…28 GJ, so "kymmeniä" overstates the reference value a little. — Write "noin kymmenen tai muutamia kymmeniä gigajouleja".

## Checked
- Hash 49df6a58b4ea100d at the start and the end (`--exercises --lang fi-easy`).
- Delta only: fy2-7-L2-11 (added). Round 1 blocking item fixed: the reason marked correct now reads "Teho on $0{,}5\,\text{kW}$ ja aika $8760\,\text{h}$ … antaa kilowattitunteja", which is correct.
- Round 1 polish fixed: the correct reason's feedback now calls kWh an energy ("sen verran energiaa kuluu, kun teho 1 kW on käytössä yhden tunnin").
- Recomputed in one script with E = Pt: 0,5 kW · 8760 h = 4380 kWh = 1,58·10^10 J, so the order of magnitude is 10^10 J. The extremes 0,25 kW and 0,9 kW give 7,9·10^9 J and 2,8·10^10 J. Both are also 10^10.
- Option distractors: 3600 J/kWh gives 1,6·10^7 J (10^7); one month (730 h, 365 kWh) gives 1,3·10^9 J (10^9); 5 kW gives 1,6·10^11 J (10^11). 8760 : 730 = 12 ("yli 10 kertaa"). Exactly one option is correct.
- Reasons: 0,5 kW · 3,2·10^7 s = 1,6·10^7 kJ; 5 kW gives 43 800 kWh; 4380 · 3600 J = 1,6·10^7 J (one thousandth of the right value). Every feedback is right, and exactly one reason is correct.
- answers.py runs and its decade asserts hold. A mean power of 0,5 kW without electric heating is realistic for a flat, and the task stays inside FY2 (E = Pt, kWh).
