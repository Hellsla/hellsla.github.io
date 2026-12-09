VERDICT: PASS
CONTENT-HASH: 77a0c2340110a1e1
SCOPE: delta added-exercise from d6e6786768630175 base 16be6589b711

## Blocking

## Polish
- exercises.json fy2-7-L2-11 text and solutions.md Järkevyys — "noin 0,5 kW" (4380 kWh/a) is about twice a typical Finnish apartment without electric heating (about 2000 kWh/a, 0,2–0,3 kW). The solution calls it "tavallinen asunto". The decade does not change: 2000 kWh = 7,2·10^9 J → 10^10. Mark it as an example value or use 0,3 kW (C, no wrong picture of the decade).
- exercises.json fy2-7-L2-11 correct reason — "Teho on 500 W ja aika 8760 h, joten E = Pt antaa kilowattitunteja": 500 W · h gives watt-hours. Write "0,5 kW" there (C).
- solutions.md Järkevyys — "Joulut" should be "Joulet"; "gigajoulejaa" should be "gigajouleja" (language only).

## Checked
- Hash 77a0c2340110a1e1 at the start and at the end.
- Delta only: fy2-7-L2-11 added.
- The model is E = Pt with the mean power, and the solution states that condition. 1 kWh = 3,6·10^6 J is given and derived. In FY2 scope.
- One script: 0,5 kW · 8760 h = 4380 kWh = 1,58·10^10 J → 10^10. At 0,25…0,9 kW: 7,9·10^9…2,8·10^10 J, the same decade.
- Options: 3600 J/kWh → 1,6·10^7 → 10^7; one month (730 h) → 1,3·10^9 → 10^9; 5 kW → 1,6·10^11 → 10^11. Exactly one option is correct, and each feedback is right.
- Reasons: kW·s = 1,6·10^7 kJ (×1000 for J), 5 kW peak vs mean, 1 Wh = 3600 J. Each feedback's numbers are right, and exactly one reason is correct.
- answers.py block matches (reference 1,58·10^10 J, decade 10).
