VERDICT: PASS
CONTENT-HASH: 178e772f13a2696a

## Blocking
(none)

## Polish
- s2 a Järkevyys says the surface "tuntuu kuumalta", while d's model answer and criterion say "Takan pinta on vain vähän lämmin". Something like "selvästi viileämpi kuin kamiinan pinta" would make them agree. (Carried over from the last report.)
- s1 b Periaate: "lämpöä, joka johtuu halliin ja betoniin" reads as heat flowing out of the ice. The rubric's "johtuu hallin ilmasta ja betonista" is the clearer direction, so the two could use the same wording.
- s6 c: the question asks what share went "ilmaan", but the answer also counts conduction to the hub and rim. Wording such as "siirtyi levyistä pois" would match the answer (C).
- s6 d: engine braking comes mostly from pumping losses, not only from "moottorin kitka" (C). The rubric line should not penalise a student who names pumping losses.
- s5 c: Hyväksytään myös covers only a. Other justified improvements could be accepted, for example a larger ice mass or stirring with the lowest temperature read.
- s7 a Järkevyys is circular, because it checks the result against the task's own data. A comparison with the 900 J/(kg·K) order of magnitude would be a real check.

## Checked
- The hash read 178e772f13a2696a at the start and at the end.
- s2 text: "varastoi energiaa kiveen ja luovuttaa sitä lämpönä huoneeseen pitkään" is correct. The stone stores internal energy, and the energy leaves as heat. "Kivimassa luovuttaa lämpöä" and "Talo menettää lämpöä" are transfer wording and are fine. A grep finds no "lämmöksi", "lämpöenergia" or "sisältää lämpöä" anywhere outside the flagged mistake. "laskettu sulamislämmöksi" (s5 b) names the quantity, so it is fine.
- I recomputed every answer in my own script, independently of answers.py, and all of them agree:
  - s1: 21.88 GJ, 17.37 h, 82.4/15.5/2.1 %, 2.69 h and 14.3 h, 6080 kWh; the "3,8 GJ" mistake also checks.
  - s2: 81.6 K, 1.667 kW, 35.8 %, 33.5 kg.
  - s3: least-squares 0.13255 g/W, 2.263 MJ/kg and 68.9 W; read from the line 2.256 MJ/kg and 69.9 W. Line values 4.1 g and 136.7 g match the read points. The single run gives 2.54 MJ/kg, and 600/530 = 1.13.
  - s5: 370.8 and 333.0 kJ/kg, the mistake 431 kJ/kg, and 37.8 kJ/kg as the difference.
  - s6: 31.5 K, 133.7 K (g = 9,81), the mistake 247 K, 40.2 %, 240 s, 7.5 kW and 3.0 kW.
  - s7: 0.222 K/s, 900 J/(kg·K), 0.45 %, 360 s and 358 s.
  - s8: 53.88 kJ, 20.11 kJ, 0.0489 kg and 0.1011 kg, the mistake 0.0898 kg, and 33 % against 37 %.
- Figure fy3-6/heating-line is drawn from (0 s; 20 °C) to (180 s; 60 °C), as s7 reads it.
- Physics:
  - s4: the density maximum, the stratification, the latent heat conducted through the ice, the slower growth of thick ice and the insulating snow (kohvajää) are all correct.
  - s5: the mug argument is right. The mug cools from 21.0 °C to 14.3 °C and gives energy to the ice, so leaving it out lowers s.
  - s8: the lopputila logic is correct, 0 °C with ice left.
- Rubric points add up in every part. Every criterion asks only what its task gives. Significant figures and "vähintään"/alaraja are justified. The scope stays within FY1–FY4 with no later-course physics.
