VERDICT: PASS
CONTENT-HASH: e2e6029bdf0523d7

## Blocking
None.

## Polish
- fy2-k5 b rubric: "laskenta ei varastoi merkittävästi energiaa" reads more naturally as "palvelin ei varastoi".
- Osa 3: both tasks are number-and-judgement; no experimental or data-driven design task. Acceptable (k6 reads a table, k7 builds a model); consider an experimental variant later.
- fy2-k1-d "Sitä ei voi päätellä" is a weak distractor and k1-i is a bare multiplication; the real errors carry the items.
- fy2-k6-d is 7 p in one calc part; the rubric splits it, but it is long. Fair for Osa 3.

## Checked
- Delta (88.4b, B 535): k6 d Vastaus now "vaihtelee voimakkaasti vuorokauden aikana" and k5 b rubric 3 "Osa lämmöstä karkaa"; only these two lines changed (git diff), applied identically in fi, en, fi-easy. Both match the data (900-5600 MW of 9000 MW, three times of day; 30 % heat not recovered). No other mention, answer, rubric or figure contradicts them. practice.py check FY2/koe OK.
- Round 3 change only: the k4 e) model answer now shows the two differences as aligned display rows with ΔE (880 − 860 = 20 kWh; 880 − 440 = 440 kWh). The numbers, the uncertainty bound 40 kWh and the conclusions are unchanged and match answers.py (k4-e-diff). The layout is clearer and the symbol is named before the numbers.
- Earlier rounds still hold. Structure: Osa 1 10 x 2 p, Osa 2 two of four at 15 p, Osa 3 one of two at 20 p; maximum 70 p, 120 min realistic. practice.py check OK.
- Osa 1 tests understanding with misconception distractors. Osa 2 meets the core whichever two tasks are chosen (P = E : t, eta, E = Hm, graph from data, uncertainty, explanations). Osa 3 is authentic, labelled source: example, names no formula, and starts accessibly.
- Solutions follow Annettu to Järkevyys with real common mistakes. Scope respected (no work, Q = cmΔT, chained efficiencies).
- Hash unchanged at the end.
