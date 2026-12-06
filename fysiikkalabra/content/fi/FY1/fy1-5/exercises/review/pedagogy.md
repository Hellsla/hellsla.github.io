VERDICT: PASS
CONTENT-HASH: 0c10337e9c99bdd1
SCOPE: delta added-exercise from 6add220260fdab98 base a8afc1694213

## Blocking

## Polish
- exercises.json fy1-5-L2-09, option 10^3 feedback: "36 h on muunnettu sekunneiksi kertoimella 60" is imprecise (36·60 = 2160 is minutes). Write "36 h kerrottiin vain luvulla 60, jolloin minuutit luettiin sekunneiksi".
- solutions.md Järkevyys: add one clause that 36 h of walking without rest is unrealistic, so the answer is the model's estimate.

## Checked
- Round 2 fixes verified: 10^7 feedback now 36·3600·60 = 7,8·10^6 s and 0,08 km/h (correct); the 5 m/s reason feedback gives 18 km/h, about 10 h (3,6·10^4 s) and says it rounds to the same power by luck, so the reasoning is still marked wrong.
- Reference 36 h = 1,3·10^5 s (mantissa 1,3, R1 holds); 4…6 km/h gives 1,08…1,62·10^5 s, all 10^5 (R2 holds); 5 km/h is defensible.
- Wrong options each name a real error and compute it: 10^3 (factor 60, about 650 km/h), 10^4 (car speed 50 km/h, 1,3·10^4 s), 10^7 (double conversion).
- Reasons: t = sv (unit km²/h), "km/km/h gives seconds directly", km/h read as m/s are nameable errors with consequences.
- Level 2 fits (s = vt solved for t, conversion, an assumption); no repeat of the worked example or of L2-02, L3-03 or the Voyager tasks; the whole set's mix of kinds is good.
- Situation first, question last as its own sentence; Finnish reads well; options and reasons are short enough for 360 px (layout checks green).
