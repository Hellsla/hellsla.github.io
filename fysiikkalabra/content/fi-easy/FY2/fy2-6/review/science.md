VERDICT: PASS
CONTENT-HASH: 645cc889fd4affe4

## Blocking
None.

## Polish
- inquiry.json:266 (siirto) — "kolme merkitsevää numeroa kuten tehossa 1600 MW": 1600 does not show three figures (guardrails: trailing zeros of an integer usually do not count) — answer 14 TWh with two figures, or give another reason for the third figure.
- inquiry.json:386 (tarkistus-3) — the criterion requires an environmental effect of both, but the prompt names the environment only as one example of the three criteria — ask for it in the prompt, or drop "kummastakin" as a requirement. The Finnish version has the same mismatch.

## Checked
- Full review: lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py; the exercise set was not judged.
- Recomputed with own formulas: 36 GWh; 2.30 GW (8784 h); 320; 7.3 GW and mistakes 8.4, 11.6, 0.6; example 1598 kW, 0.32, 43.8 GWh; 14.0 TWh (17.5 %); 8.76 GWh; 122 640 "GW", about 36 times the world's mean power. All agree with the texts and lesson-answers.py.
- Production table sums to 79.9 TWh; nuclear 39 %, wind 25 %, fossil and peat 4 %. The statistics were not compared with the source.
- Figures looked at in the 390 px captures. Bars: 10.5 units per TWh, right for all six. Power axis: points at the right place on the logarithmic scale.
- Wind-year figure: areas above and below the mean line agree within 0.2 %; mean of the curve 1.50 MW.
- Conversion-chain figure: solar has no generator, every plant loses heat: right.
- Changed theory: supply must cover consumption, export and losses; frequency falls below 50 Hz in a shortage; capacity factor; P is the mean power when the power varies: right.
- One correct option in every choice item; distractors, feedback, model answers and exit ticket agree with the theory.
- Hash the same at the start and at the end.
