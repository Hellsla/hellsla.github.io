VERDICT: PASS
CONTENT-HASH: 41911b17219536c8

## Blocking

## Polish
- content/fi-easy/FY6/fy6-15/inquiry.json:178 (johtopaatos `model`) — "kymmeniä milliampeereja, eli sadasosa sulakkeen nimellisvirrasta": 30–50 mA is 1/330–1/200 of 10 A — "alle sadasosa".
- content/fi-easy/FY6/fy6-15/inquiry.json:177 (johtopaatos `prompt`) — promises two questions but asks three — "kolmeen kysymykseen".
- content/fi-easy/FY6/fy6-15/lesson.md:121 — "Suurjännitejohtimet ovat paljaita": covered 20 kV overhead conductors and cables also exist — "yleensä paljaita"; the same in the last feedback of ennuste-2 (inquiry.json:104).
- content/fi-easy/FY6/fy6-15/lesson.md:30 — a short circuit is described as the "lyhyintä reittiä"; what matters is the very small resistance, not the length — "reittiä, jonka resistanssi on hyvin pieni, ilman laitetta".
- content/fi-easy/FY6/fy6-15/lesson.md:249 — 4500 W : 200 V = 22.5 A is written as about 22 A — "22,5 A" or "noin 23 A".

## Checked
- Both earlier Blocking items are fixed: the rated-current definition, and the model answer on what protects the cable.
- Recomputed in one script and agreeing: 2300 W, 3680 W, 7.8 A, 8.7 A, 13.9 A, 22.6 A, 1.15/11.5/230 mA, 19.6 A, 12.6 A, 131 W, 2.56 times.
- Mistake values recomputed: 0.0719, 8.87, 45.4, 88 167; each matches the error its feedback names.
- Worked example: symbolic first, conversions and rounding right; 1.2 times the rated current may not trip the fuse.
- Rendered figures at 390 px: parallel group, socket and conductor colours, fault-current paths, RCD (I_L − I_N = I_v), step voltage.
- Class marks: the III is a page overlay on the picture and shows in both the class figure and the option; all three match the text and feedback.
- Effect scale: tick, band and mark positions agree with the logarithmic axis; thresholds match the table and texts.
- Choice items: exactly one correct option each; distractors wrong and their feedback right.
- Conditions stated: TN system, devices in phase, uniform field, dry shoes and floor, 50 Hz and duration.
- Scope fits FY6; hash the same at the start and the end.
