VERDICT: PASS
CONTENT-HASH: c1d8f7b549f3daa7

## Blocking
None.

## Polish
- unit.md, Lämpötasapaino: "Jos ei riitä, jäätä jää jäljelle ja lämpötila on tasan 0 °C" does not hold when very cold ice freezes all of the water. Then only ice is left and the final temperature is below 0 °C. Suggest: "…tai kaiken veden, jolloin lopputila on alle 0 °C". This is unchanged from round 2.
- s6 b Järkevyys: "noin 150 °C:seen" assumes a starting temperature of about 20 °C that the text never states. The sentence also says "jarruihin" where it means the discs. This is unchanged from round 2.
- s6 d: engine braking is put down to "moottorin kitka" alone. Pumping and compression work on the gas should be named too, with a Hyväksytään myös line for it. This is unchanged from round 2.
- Notation: lt-6 and masto write ΔL and L₀, but the unit text writes l₀ and Δl. This is unchanged from round 2.

## Checked
- Round-3 change, s8 c (model answer and criterion 3). The argument is physically correct. A final temperature below 0 °C would need all of the water to freeze. That would release at least 20,1 + 66,8 = 86,9 kJ, but ice starting at −12 °C can absorb less than 3,78 kJ while it stays below 0 °C. The text gives a shorter version of the same argument: cooling the water to 0 °C alone (20,1 kJ) already exceeds 3,78 kJ, so the ice reaches 0 °C and liquid water remains. This argument is sufficient. It no longer relies on the claim that the water "only gives energy". Criterion 3 asks only what the model answer shows, and it uses only the results of parts a and b, as the task tells the student to. The model answer, criteria 1–4, hints 2–3, the part d principle and the Yleisiä virheitä list all agree: the final state is 0 °C with ice left. The points add up: 1 + 1 + 1 + 1 = 4.
- I wrote one script that recomputes every answer from the task text with my own formulas and printed it beside answers.py. All values agree: s1 21,88 GJ and 17,37 h; s2 81,6 K, 1,667 kW and 35,8 %; s3 least squares r = 2,263 MJ/kg, P_h = 68,9 W, single run 2,542 MJ/kg; s5 370,8 and 333,0 kJ/kg; s6 31,5 K, 133,7 K, 40,2 % and 7,52 kW; s7 900 J/(kg·K) and 360 s; s8 53,88 kJ, 20,11 kJ and 0,1011 kg.
- The unit text, inquiry and figures are unchanged since my round-2 PASS (git diff b7184d86b8 touches only s8 c in the fi files). My round-2 checks of the inquiry numbers, the choice keys and the kayra/hero figure values still hold.
- The unit hash was c1d8f7b549f3daa7 at the start and at the end of the review.
