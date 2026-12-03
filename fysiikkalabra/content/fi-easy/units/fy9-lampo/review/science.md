VERDICT: PASS
CONTENT-HASH: 05e1567fe669ac56

## Blocking
(none)

## Polish
- s2 a Järkevyys says the surface "tuntuu kuumalta", but d's model answer and rubric say "Takan pinta on vain vähän lämmin". These should agree. (Carried over.)
- s1 b Periaate: "lämpöä, joka johtuu halliin ja betoniin" reads as if the heat flows out of the ice. The rubric's "johtuu hallin ilmasta ja betonista" gives the right direction. (Carried over.)
- s6 c asks what share went "ilmaan", but the answer also counts conduction to the hub and rim (C). (Carried over.)
- s6 d: engine braking comes mostly from pumping losses, not only from "moottorin kitka" (C). Do not penalise a student who names them. (Carried over.)
- s5 c: Hyväksytään myös has nothing for c. Other justified improvements could be accepted. (Carried over.)
- s8 Yleisiä virheitä, first bullet: "lämpötilan muutokseksi otetaan 0 °C jään −12,0 °C:n sijasta" mixes up a temperature with a temperature change. Something like "jään lämpenemiseksi otetaan 0 K eikä 12,0 K" would be clearer.
- s8 d rubric (calculation): the remaining mass is written as $m_\text{j}$, but $m_\text{j}$ is the initial ice mass. The solution uses $m_\text{jäljellä}$, and the rubric should too.

## Checked
- Hash 05e1567fe669ac56 read at the start and at the end.
- One script of my own recomputed every answer from the task text and printed it next to answers.py. All values agree:
  - s1: 21.88 GJ; 17.37 h; shares 82.4/15.5/2.1 %; 2.69 h and 14.3 h; 6080 kWh; the mistake "3,8 GJ".
  - s2: 81.6 K; 1.667 kW; 35.8 %; 33.5 kg.
  - s3: fit 0.13255 g/W gives 2.263 MJ/kg and 68.9 W. The read line gives 2.256 MJ/kg and 69.9 W. Line values 4.1 g and 136.7 g match the read points. Single run 2.542 MJ/kg; 600/530 = 1.13; check 70 g.
  - s4: 3.06 MJ/m² per cm.
  - s5: 370.8 and 333.0 kJ/kg; the mistake 431 kJ/kg; ice-warming share 8.8 %.
  - s6: 31.5 K; 133.7 K; the mistake 247 K; 40.2 %; 240 s; 7.5 kW and 3.0 kW.
  - s7: 0.222 K/s; 900 J/(kg·K); 0.45 %; 360 s and 358 s.
  - s8: 53.88, 20.11 and 3.78 kJ; 0.0489 kg melted and 0.1011 kg left; the mistake 0.0898 kg; 33 % against 37 %.
- s8 a after the line re-break: the substitution is $2100\cdot0{,}150\cdot12{,}0 + 334\,000\cdot0{,}150 = 3780 + 50\,100 = 53\,880$ J. Signs, units and order are correct.
- Physics:
  - s8: the logic for the final state is right (0 °C with ice left, and $Q_1 < Q_v < Q_a$).
  - s5: the mug argument is right (the mug cools from 21.0 to 14.3 °C, so leaving it out lowers s).
  - s3: a constant loss shifts the line but leaves the slope unchanged.
  - s4: the density maximum, stratification, latent heat conducted through the ice, and snow as an insulator are all correct.
  - s7: the figure catalogue's heating-line runs (0 s; 20 °C)–(180 s; 60 °C), as the task reads it.
- House rule: a body stores energy, not heat. s2 says "varastoi energiaa kiveen ja luovuttaa sitä lämpönä", and the s2 mistakes list corrects "sisältää lämpöä". A grep finds no "lämpöenergia", "varastoi lämpöä" or "sisältää lämpöä" outside that mistake.
- Rubric points add up in every part (totals 15/15/20/15/15/15/14/16). The criteria ask only what the tasks give. Significant figures and the lower and upper bounds are justified. The scope is FY1–FY4 with nothing from later courses.
