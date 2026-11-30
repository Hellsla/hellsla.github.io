VERDICT: FAIL
CONTENT-HASH: 187d66244866895b

## Blocking
- inquiry.json:297 (virhe, correct feedback): B. "Mitattu kynnysjännite on kaikilla LEDeillä hieman pienempi kuin hf/e, noin 0,1 V" is stated as general, but the theory says the difference "ei ole yleispätevä ... eikä välttämättä sama kaikilla LEDeillä". It holds only for this chapter's data. Fix: "Tämän luvun aineistossa mitattu kynnysjännite on kaikilla LEDeillä noin 0,1 V pienempi kuin hf/e."

## Polish
- inquiry.json:105 (sim model box): "kuten oikeissa LEDeissä" reads as universal. Write "kuten oikeissa LEDeissä yleensä", the word the theory uses.
- exit-ticket.json:4: GaN violet laser diodes often turn on at or above hf/e. Write "voi poiketa tästä hieman" instead of "yleensä hieman tätä pienempi".
- lesson.md:60 and inquiry.json:59 make photon creation the cause of the threshold. The mechanism is the junction barrier, about E_g/e; a Si diode has a threshold and gives no light. One clause fixes it.
- lesson-answers.py:942: the comment says 6,68e-34, but the answer is 6,7e-34.

## Checked
- One script recomputed every answer with my own formulas, and all agree:
  - koe-1, the koe-2 curve and its U_k 1,879 V
  - fit k 4,054e-15 V s, b −0,050 V, h 6,494e-34 J s (−2,0 %)
  - worked example 6,515e-34; pysahdy answers; siirto 953,8 nm
  - tarkistus-2 6,675e-34; exit ticket 3,06 V; every mistake value
- Figure iu (to scale) matches the model to within 0,14 mA, with intercepts 1,88 / 2,30 / 2,52 V. Figure sovitus: points, line and triangle match the fit.
- Figure ryhma passes through (4,6; 1,80) and (7,0; 2,80). The spectra figure's peak, width and lamp slope are right, and it is marked not to scale.
- sim.js implements the stated softplus model, and the circuit is right (diode direction, voltmeter across the LED, 30 mA warning).
- koe-1 locks U and varies λ; koe-2 locks λ and varies U. simState gives I.
- Predictions, virhe and tarkistus-1 each have exactly one right option, and every distractor's feedback is right.
- Energy goes to internal energy as the guardrail requires. Scope fits FY8.
