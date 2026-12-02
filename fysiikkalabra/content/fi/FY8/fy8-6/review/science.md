VERDICT: PASS
CONTENT-HASH: a3dea478ae5c304c

## Blocking

## Polish
- inquiry.json:105 (sim model box): "kuten oikeissa LEDeissä" reads as universal. Write "kuten oikeissa LEDeissä yleensä", as the theory says.
- exit-ticket.json:4: GaN violet laser diodes often turn on at or above hf/e. "voi poiketa tästä hieman" is safer than "yleensä hieman tätä pienempi".
- lesson.md:172 and inquiry.json ennuste-2 make photon creation the cause of the threshold. The mechanism is the junction barrier, about E_g/e; a Si diode has a threshold and emits no light. One clause would fix it.
- inquiry.json virhe, correct feedback: in the data the difference is 0,06–0,12 V. "noin 0,1 V" is acceptable, but "lähes sama" would describe it more exactly.

## Checked
- Round 1 finding fixed: the 'Etsi virhe' correct feedback is now limited to this chapter's data and agrees with the theory ("ei yleispätevä").
- One script recomputed everything with my own formulas, and all agree:
  - kertaus frequencies; koe-1 currents (17,8 / 13,9 / 11,1 / 0,109 mA, about 0 for blue and violet)
  - the koe-2 curve and U_k 1,880 V
  - the six-LED fit: k 4,054e-15 V s, b −0,050 V, h 6,494e-34 J s (−2,0 %); the 1/λ mistake 1,215e-6 V m
  - worked example 6,515e-34 J s (−1,7 %); pysähdy answers 1,4 / 2,5 V / 6,7e-34
  - siirto 953,8 nm and its mistakes; tarkistus-2 6,675e-34 and k 4,167e-15; exit ticket 3,06 V
- sim.js diff since b3ee786: only the note paragraph under the sim was removed. The model (softplus, s 0,035 V, R 18 Ω, U_k table) is unchanged and matches calc, sim-spec and lesson-answers.py. The 1280 px capture shows 6,73 mA at 2,00 V, as the model gives.
- Hero figure is now a picture (teacher-figure): red and yellow are bright and blue is dark at one voltage, which is consistent with the model. Green looks brighter than "himmeästi", but that is a matter of illustration.
- The remaining diff since the last report is the lesson-answers.py comment (6,7e-34, now right).
- koe-1 locks U and varies λ; koe-2 locks λ and varies U; simState gives I at those values.
- Every distractor in ennuste-1, ennuste-2, virhe and tarkistus-1 is wrong, and its feedback gives the right reason.
- The figures checked in round 1 (iu, sovitus, ryhma, spektrit) are unchanged.
