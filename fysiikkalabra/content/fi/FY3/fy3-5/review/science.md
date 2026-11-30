VERDICT: PASS
CONTENT-HASH: a072cb76bb4b68c7

## Blocking

## Polish
- inquiry.json kokeile `model` — "Pieni ero johtuu lähinnä siitä, että hiukkasia on vain 40: … työ vaihtelisi noin 11–15 J". I reimplemented the model and ran it with 12 seeds: a slow insulated push gives 12,5–15,5 J (mean about 13,6 J), and a 4× slower piston still gives about 13,3 J. So part of the 0,3 J excess over 12,8 J comes from the piston's finite speed (the same mechanism as the fast push), not only from N = 40 — write "noin 12–16 J" and "osin myös siitä, että mäntä ei ole äärettömän hidas".
- inquiry.json check-c2, last option's feedback — "Se mittaa hiukkasten keskimääräistä liike-energiaa", said here of a stone and water. The theory limits this to gases ("kaasussa"), and the guardrail says solids and liquids are mainly vibration — use the theory's words "lämpöliikkeen voimakkuutta".
- lesson.md:153 — "lasketaan … voiman ja matkan tulona". This holds for a constant force; the siirto task correctly says "keskimääräisellä voimalla" — add "(vakio- tai keskimääräisen)".
- lesson.md:124 — "energiaa siirtyy itsestään kuumemmasta kylmempään". The guardrail wording is "nettomääräisesti" — add that word, or leave it as a C-level simplification.
- lessons/FY3/fy3-5/lesson-answers.py — computes only the retrieval numbers. The example's 110 J, virhe 160 J, siirto 5,4 J (mistakes 6,6 and 599,4), check-2 30 J (mistakes 230 and 10), the exit ticket's 180 J and the pysähdy's −30 J are not computed there. All of them are correct (recomputed).

## Checked
- I recomputed every inquiry, worked-example, pysähdy and exit-ticket number, and the mistake values, in one script. All agree, including the signs (W into the system is positive) and the significant figures.
- I ran the real simulation in Playwright at the experiments' settings. Slow push, insulated: W = ΔU = 13,14 J, ΔT = 36,6 K. Fast push, insulated: 19,06 J, 53,1 K. Slow push, conducting, after waiting: W = 12,38 J, Q = −12,38 J, T = 293,15 K, p = 1,333 p₀. Push and pull back: W ≈ 0,08 J. These match every feedback, the conclusion and sim-spec.
- Physics of the sim: (4/3)^0,4 gives 329 K and W_ad = 12,8 J. C = 0,359 J/K = 2,5 nR for 0,50 g of air. The isothermal W is 12,1 J, so 12,4 J is plausible. ΔT/W = 1/C = 2,79 K/J. The mean speed relative to the piston is 53× (slow) and 3,5× (fast), as stated.
- Experiments: koe-1 locks the walls and varies only the push, koe-2 locks the push and varies only the walls. simState gives W, Q, dU, dT, T and p.
- Predictions, koe-2 question, check-1, check-c2, virhe: exactly one correct option in each. Every distractor's feedback is right.
- The first law is stated with its condition (kinetic and potential energy unchanged). The isolated system matches the glossary. The melting example states its conditions (pure ice, normal pressure). No "lämmöksi".
- The sim's limits are stated (2D, 40 particles, rotational energy, a real piston is much slower). check-3's "suunnilleen sama työ" is consistent with that.
- Figures 2–4: the signs and directions are correct.
