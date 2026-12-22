VERDICT: PASS
CONTENT-HASH: 7f9a1e17fbf4dafc

## Blocking
None.

## Polish
- Prediction 1 option figures (`OPT_SHAPES` in figures.py): `opt-line-down` is drawn with 1.5 V and 0.30 V/A, and its caption calls the points "measured points" of a new AA battery. The model the feedback quotes is 1.60 V and 0.20 Ω. Call them sketched points, or use 1.60 V and 0.20 Ω.
- Potential figure: E comes before R_s, but the model figure has R_s next to the negative terminal. The terminal voltage is the same either way, but saying that the order inside the battery does not matter would help.
- tarkistus-3 model answer: "half of the voltage across each internal resistance" needs a reference: half of what one battery would have with the same current.

## Checked
- Definitions agree with the glossary. U = E − R_s I, I = E/(R + R_s) and I_k = E/R_s are derived from Kirchhoff's voltage law, with the conditions stated (E and R_s constant; extrapolation assumes R_s unchanged). The series and parallel rules, the reversed cell (2E smaller) and the unequal parallel cells are right. The car-start mechanism and its cold effect are right. The cell data (21700, tens of mΩ), the AA cell's 1.6 V and 8 A, and the car battery's >1000 A are realistic.
- I recomputed all the numbers in my own script, and all agree with lesson-answers.py: experiments 1–3, R_s = 0.2004–0.2006 Ω from the readings (inside the relative tolerance), the worked example (0.3586 Ω, 4.406 A), kertaus, virhe, siirto (10.44 V, 0.69, 1050 A), the check-graph least-squares fit (−2.000 V/A, 9.000 V) and the exit ticket (5.0 A). The ui-graph is to scale (1.50 V, 5.0 A, triangle 1.2→0.6 V).
- Each choice item has exactly one correct option, and the feedback is right. In tarkistus-1 the E-drop distractor is really wrong: for a 3 Ω lamp, E alone gives a power ratio of 0.82, R_s gives 0.48.
- Experiments: the locks isolate R (koe-1, koe-3) and the connection (koe-2). simState gives I and U. The numeric mistakes (1.0 = R, 1.2 = R + R_s) and the hints are correct.
- The sim (code and 1280 px shot) implements the lesson's model: ideal meters, switch, least-squares line, per-cell glow R_s I², conventional current. Its limits are stated in the `model` box, and nothing in it misleads.
- The model figure's polarity and arrows are correct. The connections figure is correct. Scope is within FY6; the charging circuit is left to fy6-9.
