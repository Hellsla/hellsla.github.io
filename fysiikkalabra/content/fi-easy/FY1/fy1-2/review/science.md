VERDICT: PASS
CONTENT-HASH: 58e93d5bc5e08f89

## Blocking

## Polish
- inquiry.json:124 — "n = 8,00" is not in the slider's caption, which reads d = 10^8,00 km (open from round 1).
- inquiry.json:154 — quotes 3340 s "in the table", which prints 3336 (open from round 1).
- inquiry.json:62, 71, 236 — 142,2 AU; the sim prints 142 (open from round 1).
- inquiry.json:69 — "tens of hours" for 19.7 h; "about 20 hours" (open from round 1).

## Checked
- Round 2: judged the diff of commit 3e6926385e and what it touches; the rest of the lesson is unchanged since round 1.
- Both round 1 Blocking items fixed: 106, 124, 235, 236 and 241 no longer call light travel time a unit of distance; 236 and 241 give unit replacement for km and AU only, and division by c for the time.
- Lines 19, 259, 443, 444, 450 and the hero's alt text now speak of ways of expressing the distance; 443, 444, 449 and 450 agree with each other.
- Searched inquiry.json, lesson.md, figures.json, exercises.json and solutions.md: the same claim is nowhere else; the light-year is correctly a unit of length.
- Recomputed the numbers in the changed lines: 33.4, 334 and 3340 s; 6.68 AU; 19.7 h; 8.32 min; 4.50·10⁹ km.
- Prediction 2 still has exactly one correct option, and its feedback agrees with experiment 1.
- From round 1, not redone: Voyager model, simulation behaviour, experiment values, theory and figures.
- Changed lines compared with the Finnish text: same physics and numbers.
