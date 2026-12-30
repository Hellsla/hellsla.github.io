VERDICT: PASS
CONTENT-HASH: 991da22040342df8

## Blocking

## Polish
- lang/en.json (sims.fy7-3 legend "selite") — longer than 15 words, so sim-embed.js folds the colour legend into a second closed box; shorten, e.g. "Green: field lines. Purple: current. Graph: $B$ on the axis."
- content/en/FY7/fy7-3/inquiry.json (mittaus) — the lesson's measurement sits in the closed further-investigations box — mark it "core": true.
- content/en/FY7/fy7-3/inquiry.json (tarkistus-1) — repeats the theory figure (current up, compasses anticlockwise) — let the current flow down.
- content/en/FY7/fy7-3/inquiry.json (mittaus text) — "A group determined it by measurement. A group measured" — "A group determined it by measurement. They measured".
- content/en/FY7/fy7-3/lesson.md (Formula) — "long solenoid" only in the formula name; the lesson says "coil" — "magnetic flux density of a long coil".

## Checked
- Delta: inquiry.json:326 model answer now gives $B_\text{h}$ for each measurement (14, 15, 14, 15 µT), meeting the first criterion.
- Table row agrees with the slope result of about 15 µT.
- Return-wire bullet states its condition and trend; the English is clear and matches the Finnish.
