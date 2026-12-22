VERDICT: PASS
CONTENT-HASH: 96abc4dbab75b678

## Blocking

## Polish
- inquiry.json check-c2, feedback of the option "Kivestä siirtyy veteen lämpötilaa" — "Se mittaa hiukkasten keskimääräistä liike-energiaa" is said of a stone and water, but the lesson says it only for a gas ("kaasussa se kertoo …"). It is fair classically (C), but it does not match the guardrail wording — write "kuvaa hiukkasten lämpöliikkeen voimakkuutta", as Ydinajatus does.
- inquiry.json kokeile `model` — "Pieni ero johtuu lähinnä siitä, että hiukkasia on vain 40": the finite piston speed (1/50 of the mean speed) also adds a little work above the quasi-static 12,8 J — "osin" instead of "lähinnä", or name both causes.
- inquiry.json check-2 solution, Vastaus — the reason for the significant figures ("kokonaisina jouleina") does not say why two figures. For an addition the decimal place decides — "tarkkuus kokonaisina jouleina, kuten tiedoissa".
- sim.js draw — when ΔU is −0,0, the bar's value label sits below the zero line while Q and W sit above it. This is cosmetic only: `txs` already prints 0,0.

## Checked
- Sim run headless (current sim.js, the diff since 014a595 is drawing and the decimal sign only, no change to step/update/simState). Slow and insulated: W 13,14 J, T 329,7 K (ΔT 36,6 K), 19,0 s. Fast and insulated: W 19,06 J, ΔT 53,1 K. ΔT/W = 1/C = 2,79 K/J in both. Conducting: W 12,37 J and Q settles at −12,37 J, ΔU 0, p 1,333. Every one of these matches pred-1, pred-2, koe-2's question, johtopäätös, howto and sim-spec.
- Adiabatic check, my own calculation: 293,15·(4/3)^0,4 = 328,9 K, C·ΔT = 12,8 J. C = 0,50 g·718 J/(kg·K) = 0,359 J/K. Piston speed vs. mean 2D speed: about 1/53 and 1/3,5. All match the text.
- Recomputed: retrieval 9,0 J (distractors 900 / 90 / 90,1), worked example +110 J, pysähdy −30 J, Etsi virhe 160 J, siirto 5,4 J (mistakes 6,6 and 599,4), check-2 30 J (mistakes 230 and 10), exit ticket 180 J.
- Sign convention ΔU = Q + W (W done on the system): the same in Kaava, figures 3–4, every feedback, solution and exit ticket. The condition that kinetic and potential energy stay the same is stated where the law is introduced.
- Definitions (sisäenergia, lämpö, lämpömäärä, eristetty systeemi) agree with the glossary and guardrails. Melting is stated for pure ice at normal pressure. No "lämmöksi".
- Experiments: koe-1 locks the walls and varies the push, koe-2 locks the push and varies the walls. simState gives W, Q, dU, dT, T, p.
- Predictions: exactly one correct option in each, and every distractor's feedback is right with model numbers. The friction caveat is in Bea's feedback.
- Sim limits stated in the boxes: 40 particles, 2D with no collisions between particles, rotation energy, the seeded start, model values.
- Scope: first law only, W = Fs, nothing from FY4.
