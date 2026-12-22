VERDICT: PASS
CONTENT-HASH: 0361693443bfaaba

## Blocking

## Polish
- content/fi/FY6/fy6-8/inquiry.json:191 — koe-1 mistake `1.0` (U : I of one row) catches only the R = 1,0 Ω row; the same mistake on the 2, 4 or 8 Ω rows gives 2, 4 or 8 with no targeted feedback — also list 2.0, 4.0, 8.0.
- lessons/FY6/fy6-8/figures.py:317 — the prediction-1 option figures' alt text says "Mitatut pisteet", but the points are hypothetical shapes (opt-line-down: 1,5 V, 0,30 V/A, not the sim's 1,60 V / 0,20 Ω) — write "Pisteet".
- content/fi/FY6/fy6-8/inquiry.json:121 — howto says the fitted line is "jatkettu akseleille", but the graph runs to 4 A only, so for the new cell (I_k = 8 A) and two in parallel (16 A) the line ends at the plot edge, not on the I axis — add "tai kuvaajan reunaan".
- content/fi/FY6/fy6-8/inquiry.json:479 — tarkistus-3 model "kumpaankin sisäiseen resistanssiin jää vain puolet jännitteestä" does not say half of what — "puolet siitä, mitä yhden pariston sisäiseen resistanssiin jäisi samalla kokonaisvirralla".
- lesson.md, "Napajännite pienenee, kun virta kasvaa" — "jokaisesta coulombista, jolle lähde antaa energian E:n verran" mixes J/C and J; phrase as energy E per coulomb.

## Checked
- One script recomputed every number with own formulas: koe-1/2/3 tables, slope 0,2006 Ω from 3-decimal readings, worked example 0,3586 Ω / 4,406 A, kertaus 4,58 A, virhe 0,667 A / 8,0 V, siirto 10,44 V, lamp ratio 0,687, 1050 A, check-graph least-squares −2,00 V/A and 9,00 V, exit 5,0 A; all match lesson-answers.py and the text.
- Relative tolerances accept the rounded 10,4 V and every koe-1 row pair (0,199–0,201 Ω).
- Model, KVL loop, U = E − R_s I, I_k = E/R_s, series and parallel rules (identical cells, stated) correct; limits stated in Kaava, sim box and the extrapolation sentence.
- Figures: ui-graph to scale (1,50 V, 5,0 A, triangle 1→3 A, 1,2→0,6 V); potential diagram rise/drops right; model-figure current arrows − → + inside, + → − outside; check-graph line (0; 9,0)–(1,5; 6,0) fits the points.
- Sim: solve() implements the lesson's model, glow per cell R_s I², fit grouped by battery and connection, readings within the plot for R 0,5–10 Ω, voltmeter reads E with switch open.
- Experiments lock all but the varied parameter (koe-3 deliberately leaves the switch free); simState gives I, U.
- Predictions: exactly one correct each; every distractor's feedback quotes the right model values.
- tarkistus-1/-2: one correct answer, distractors and mistakes (4,0, 6,0) correctly diagnosed.
- Magnitudes realistic: AA ≈ 0,2 Ω / 8 A; car battery ≈ 0,01 Ω, 180 A starter, > 1000 A short circuit; Li-ion tens of mΩ.
- Scope within FY6 "akut" and the slot's experiment and refinements; hash identical at start and end.
