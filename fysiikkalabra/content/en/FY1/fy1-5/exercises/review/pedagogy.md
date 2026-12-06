VERDICT: PASS
CONTENT-HASH: 6ae4cd34f5979f28
SCOPE: delta added-exercise from 13dfd642d53caeba base a8afc1694213

## Blocking

## Polish
- None.

## Checked
- Round 2 fixes verified: the 10^7 s option now says about 0.08 km/h (180 km / 2160 h = 0.083); correct.
- The 5 m/s reason now gives about 10 h (3.6e4 s), under a third of 36 h; it names the cyclist speed 18 km/h and admits the result rounds to the same power of ten, which matches the solution's rule (R2 reasoning guard).
- 10^3 option: 36*60 = 2160 s, 650 km/h correct; 10^4 option: 50 km/h gives 3.6 h = 1.3e4 s, correct.
- Level 2 fits (t = s/v, unit conversion, assumed speed); no repeat of the worked example; adds a type-5 estimation to a set of calculation tasks.
- Assumption range 4...6 km/h gives 1.1...1.6e5 s; reference mantissa 1.3 (R1, R2 hold).
- Reasons (t = sv, hours read as seconds) name real errors with computed consequences.
- Solution has all steps, principle explained, conversion shown.
- Options and reasons are short and fit 360 px.
