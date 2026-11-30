VERDICT: FAIL
CONTENT-HASH: d80ffc329cd974e6

## Blocking
- [A] fy2-s2 e) Mallivastaus, Johtopäätös. The model answer begins "ero lähteiden välillä ei muuta tulosta", just after it showed that the difference changes the result by $33\,\text{kg}$ a year ("Lähteiden ero tuloksessa on $33\,\text{kg}$ vuodessa"). The task asks two separate things: how much the difference changes the result, and whether it changes the conclusion. The rubric's third criterion grades exactly that distinction. The fi and en versions say correctly that the difference does not change the *conclusion* (that wind's emission is many times smaller than coal's). Fix: "ero lähteiden välillä ei muuta johtopäätöstä: tuulivoiman päästö on moninkertaisesti pienempi kuin kivihiilen." (category 6/7: internal consistency, model answer of the assessment).

## Polish
- [Minor] The same paragraph says one thing three times: "Se tarkoittaa, että päästö on monta kertaa pienempi. Moninkertaisesti tarkoittaa tässä monta kertaa pienempi." Keep one explanation of *moninkertaisesti*.
- [Minor] fy2-s1 a) Kaava ends in $N = E/(kP_\text{n}t)$, but Sijoitus computes $E_1$ first. The same letter $E$ also has two meanings in b) Kaava. Both carried; form only.

## Checked
- Round 1 of the corrected set, full packet. The changes are the merged part a) and the new s2 e).
- I recomputed every number with my own formulas:
  - $14{,}016\,\text{GWh}$, $27{,}1 \to 28$, $43{,}8\,\text{GWh} \to 9$;
  - $3{,}116 \cdot 10^5$, $1{,}862 \cdot 10^5$ and $4{,}18 \cdot 10^3\,\text{t}$; $40\,\%$ and $99\,\%$;
  - $58{,}1$, $54{,}5$, $7$ and $73\,\text{MW}$; $7{,}1\,\text{MW}$ from solar;
  - d): $252 + 88 + 40\,\text{GWh}$, $k = 0{,}11$, $1{,}4 \cdot 10^4\,\text{t}$, $95\,\%$, $65$ and $15\,\text{MW}$, $> 50\,\text{MW}$, $11\,\%$;
  - the alternatives: $473\,\text{GWh}$, $0{,}54$, $72\,\%$;
  - s2 e): $33$, $0$ and $2460\,\text{kg}$, $1{,}3\,\%$, $21\text{–}168\,\text{kg}$.

  All agree with answers.py.
- A script compared every number in fi-easy's tasks.json and solutions.md with fi. The two sets are identical.
- In the shorter sentences of a), b), c), d), s2 a)–d) and the common mistakes, the physics is kept:
  - controllability is a property with limits;
  - nuclear power can be lowered but not raised above its rated power;
  - no method is called emission-free;
  - operational and life-cycle emissions are told apart;
  - biomass's factor is an assumption.
- The S2 explanations added in s2 b) and c) (CO2 equivalent, median, vaihteluväli) are correct.
- Points: 16 and 16. The criteria add up per part.
- The hash was the same at the start and at the end.
