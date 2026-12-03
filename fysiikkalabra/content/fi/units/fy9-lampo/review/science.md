VERDICT: PASS
CONTENT-HASH: e0d799d2c32fa286

## Blocking
None.

## Polish
- unit.md, Lämpötasapaino: "Jos ei riitä, jäätä jää jäljelle ja lämpötila on tasan 0 °C" does not hold when very cold ice freezes all of the water. The next sentence names that case but does not give its result. Suggest adding "…tai kaiken veden, jolloin lopputila on alle 0 °C". This is unchanged from round 2.
- s6 b Järkevyys: "noin 150 °C:seen" assumes a starting temperature of about 20 °C that the text never states. This is unchanged.
- s6 d: engine braking is put down to "moottorin kitka" alone. Pumping and compression work should be named too, with a matching Hyväksytään myös line. This is unchanged.
- Notation: lt-6 and masto write ΔL and L₀, but the unit text writes Δl and l₀. This is unchanged.

## Checked
- Full review, every file in the packet. The previous hash is not in git history.
- s5, the new mug temperature (21,0 °C). The physics is correct. The mug ends at 14,3 °C, so whatever its path, it gives net energy to the ice. Leaving it out makes the computed s too small, not too large, so the mug cannot explain the group's 371 kJ/kg. The solution b, criterion 4 of b and Yleisiä virheitä all say this. They agree with teacher.md's extra question: about 7,5 J/K of mug would close the remaining 1 kJ/kg. A 4 J/K mug gives 333,6 kJ/kg, so "muutama J/K" holds.
- One script recomputes every answer from the task text with my own formulas and prints it beside answers.py. All of them agree.
  - Tasks: s1 21,88 GJ and 17,37 h; s2 81,6 K, 1,667 kW and 35,8 %; s3 2,256 MJ/kg, 69,9 W and 2,542 MJ/kg (the least-squares line passes 4,1 g and 136,7 g at the read points); s5 370,8 and 333,0 kJ/kg; s6 31,5 K, 133,7 K and 40,2 %; s7 0,222 K/s, 900 J/(kg·K) and 360 s; s8 53,88 kJ, 20,11 kJ and 0,1011 kg.
  - Inquiry: aineisto 2083, amme 13,79, juhlajaat 2,027, masto 180 mm, katko 0,886 K, tarkistus-2 3,88 kg, lt-5 8,4 kJ and 25 g, tarkistus-3 80 K.
  - Every listed mistake value was recomputed too.
- Figure data: fy3-7/melting-curve (catalog: (0; −16), (20; 0), (220; 0), (300; 31,9)) gives c = 2083 and s ≈ 333 kJ/kg, and the water part ≈ 4,2 kJ/(kg·K). fy3-6/heating-line (0 s; 20 °C) to (180 s; 60 °C) matches s7. The kayra polyline is to scale: 21, 355 and 774 kJ, and −10 and 100 °C.
- Choice keys: exactly one option is correct in lt-1 to lt-6, virhe-sulaminen, kaide, kansi, jaalasi and tarkistus-1, and every distractor's feedback is correct. The boundary cases follow the guardrails (≥ 0 °C when the energy is enough). No "lämmöksi" anywhere; heat is always energy in transfer.
- The rubric points add up in s1 to s8. Every criterion asks only what its part asks and its solution shows.
- The unit hash was e0d799d2c32fa286 at the start and at the end of the review.
