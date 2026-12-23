VERDICT: PASS
CONTENT-HASH: 5579c8d593307563

## Blocking

## Polish
- exercises.json:238 and solutions.md:220 (fy3-15-L2-08) — the task asks for "the order of magnitude" but the options are 0.5, 50, 500 and 15 000 MW; in L2-10 an order of magnitude is a power of ten with the factor-3 rule — ask "About how large is the thermal power?". "Choose the nearest value" keeps the correct option unambiguous (503 MW).
- exercises.json:278 (fy3-15-L2-10) — the task text does not state the factor-3 rule that its reasons, feedback and solution use — add it as in the other order-of-magnitude tasks. 1728 t gives 10³ t under any definition.
- solutions.md:77 (fy3-15-L1-05) — "all powers are given to the nearest megawatt", but 75.0 MW is given to 0.1 MW — "all powers have three figures".
- solutions.md:300 (fy3-15-L3-03) — "over 60 % … wasted in producing the electricity": production wastes exactly 60 %, and 62 % includes the transmission — add "and transmitting".
- exercises.json:278 — "heating value" in L2-10 but "heat of combustion" in L2-03 and L3-02 for the same quantity H — use one term.

## Checked
- Full review: all 24 exercises, solutions and answers.py. All 21 numeric answers recomputed with own formulas; they agree with answers.py and lie inside the tolerance.
- Solution side values recomputed: L2-05 84.6, 88.4 and 90.0 %; L2-06 768 and 238 MW; L3-01 67.6 %; L3-03 263 and 111 kWh; L3-04 28 % and 0.635; L3-05 95 % and 84 MW.
- L3-05 d: the ideal limit at 28 °C with an 11 K difference is about 3.6 %, so "a few per cent" is right.
- L2-08 distractors: 0.50, 50 and 14 600 MW follow from the errors named.
- L2-10: 1728 t; extremes 1371 and 2244 t stay in 10³ t; 72 t → 10², 17 000 t → 10⁴; reasons 690 t and 280 t correct.
- L1-06, L2-08 and L2-10 have exactly one correct option; each distractor's feedback is right.
- Figure chain-bars: 400, 350, 150 and 140 MW in the code and in the English description; no efficiency or loss given away.
- Guardrails: internal energy then heat, efficiency limit, coefficient of performance for the heat pump, electrical and overall efficiency kept apart; scope is FY3.
- The packet's lesson brief is empty for this translation, so agreement with the lesson's formula section was not checked.
- Hash the same at the start and the end.
