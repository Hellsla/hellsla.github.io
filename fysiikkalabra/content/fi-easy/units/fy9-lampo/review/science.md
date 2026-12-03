VERDICT: FAIL
CONTENT-HASH: 9678d2ee3998814b

## Blocking
- **s2 task text (tasks.json), A, definition and internal consistency:** "Varaava takka varastoi lämpöä kiveen ja antaa sitä huoneeseen" says the stone stores heat. The unit's key concept says "Kappaleessa ei ole lämpöä, vaan sisäenergiaa", and the guardrails say the same. The s2 solution's own Yleisiä virheitä marks "kivi sisältää lämpöä" as a mistake ("Kivi varastoi sisäenergiaa"). A student who copies the task's wording into d would lose marks for it. Fix: "varastoi energiaa kiveen ja luovuttaa sitä lämpönä huoneeseen pitkään". "Kivimassa luovuttaa lämpöä" can stay as it is.

## Polish
- s2: a Järkevyys says the surface "tuntuu kuumalta", while the d model answer and criterion say "Takan pinta on vain vähän lämmin". Something like "selvästi viileämpi kuin kamiinan pinta" would make them agree.
- s5 c: the rubric credits only the three listed improvements, and Hyväksytään myös covers only a. Accept any other justified improvement as well, for example a larger ice mass to cut the relative error, reading the lowest temperature reached, or stirring.
- s6 d (repeated from the last report): engine braking comes mostly from pumping losses, not only from "moottorin kitka" (C).
- inquiry aineisto mistake 129.6 should be 129.7 (harmless).

## Checked
- I recomputed every answer in one script from the task data with my own formulas, and every one agrees with answers.py and the stated answers:
  - s1: 21.88 GJ, 17.37 h, 82/16/2 %, 2.7 h and 14.3 h, about 6100 kWh.
  - s2: 81.6 K, 1.667 kW, 35.8 %, 33 kg.
  - s3: least-squares r = 2.263 MJ/kg and P_h = 68.9 W; read off the line, 2.256 MJ/kg and 69.9 W. The accepted slope range 0.128–0.138 g/W gives 2.17–2.34 MJ/kg and 50–90 W, so the ranges are consistent. The single run gives 2.54 MJ/kg (+12.7 %).
  - s5: 370.8 and 333.0 kJ/kg.
  - s6: 31.5 K, 133.7 K (g = 9,81 m/s²), 40.2 %.
  - s7: 0.222 K/s, 900 J/(kg·K), 360 s.
  - s8: 53.88 kJ, 20.11 kJ, 0.0489 kg melted and 0.1011 kg left (33 % against 37 %).
- Revised parts:
  - s3 a: the extended line and axes from zero are consistent with c.
  - s5 b: the mug argument is right. The mug cools from 21.0 to 14.3 °C and gives energy to the ice, so leaving it out lowers s.
  - s5 c: the criteria match the model answer.
  - s6 b: mgh = Fs + Q_jarrut at constant speed is the right energy principle.
- New s8: the lopputila logic covers the boundary cases correctly (0 °C with ice left). Every criterion asks only what the task gives. Points add up: a 4, b 3, c 4, d 5.
- Rubric sums: s1 15, s2 15, s3 20, s4 15, s5 15, s6 15, s7 14, s8 16.
- Significant figures and "vähintään" rounding are right in every part.
- No "lämmöksi" anywhere.
- Scope is FY3 heat with FY1, FY2 and FY4 energy. Nothing comes from a later course.
