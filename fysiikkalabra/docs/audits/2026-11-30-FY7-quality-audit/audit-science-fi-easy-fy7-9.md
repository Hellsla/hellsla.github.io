VERDICT: PASS
CONTENT-HASH: 32f374343d0b2f9a

## Blocking

## Polish
- lesson.md:168 (lava caption) — Minor, B/causality: "Jäähtynyt pinta on harmaa, koska se säteilee lähes vain infrapunaa." Radiating infrared explains only why the crust does not glow; it is grey because of the daylight it reflects. Inherited from fi lesson.md:168. — Fix (fi first): "Jäähtynyt pinta ei enää hehku, koska se säteilee lähes vain infrapunaa."
- inquiry.json:90 (ennuste-huone, wrong option 1 feedback) — Minor: "Kivi säteilee vain infrapunaa." is stronger than the source ("kivi vain säteilee infrapunaa") and contradicts the correct option's "pääosin infrapunaa". — Fix: "Kivi säteilee lähes pelkästään infrapunaa."
- lesson.md:187 — Minor, B: "(tarkemmin 502 nm:n)" gives a 5772 K black body's peak as the Sun's exact value. Same in fi. — Fix: "(5772 K:n mustalla kappaleella 502 nm)".

## Checked
- Fidelity to content/fi/FY7/fy7-9: every number in lesson.md, inquiry.json and exit-ticket.json is identical (scripted comparison). All five figures are byte-identical in geometry and labels. Formulas, symbols, units and constants are the same. The simplified sentences keep every causal step: changing fields, an accelerating charge, thermal motion, absolute temperature.
- The fi-easy rewordings checked for physics: the submarine-lava caption "suurin osa säteilystä on infrapunaa" (true at about 1000 °C); the sparkler caption; "Molemmat ovat syvällä infrapuna-alueella"; the summary. No new error.
- Recomputed independently: 3,0 m and 12,2 cm; 4,3·10¹⁴ Hz and 7,5·10¹⁴ Hz; 9,66, 9,44 and 3,62 µm; 5773 K → 5,77·10³ K; 3,22 vs 2,47 µm; 1072 nm (mistake 1193 nm, µm 1,07); 1380 K → 1107 °C (mistake 1653 °C). All match inquiry.json and lesson-answers.py.
- Planck peaks 966, 644, 483 and 9659 nm by my own search; visible share 43,9 % at 5800 K and under 0,01 % at 300 K. Figure 5 is to scale.
- The sim (shared sim.js) implements Planck's law and finds the peak from the curve; simState.lmax is there; the experiments lock alue and vary T.
- Predictions and check-1 have exactly one correct option; the exit-ticket answers are right; Wien's law is limited to black bodies and absolute temperature.

## Scores
- Dimension 1: 4. Correct throughout; three Minor imprecisions, two inherited from fi and one a small hardening in the plain-language rewrite.
- Dimension 6, physics: 5. Model values are labelled and the experiments isolate T.
- Findings: Critical 0, Major 0, Minor 3.
