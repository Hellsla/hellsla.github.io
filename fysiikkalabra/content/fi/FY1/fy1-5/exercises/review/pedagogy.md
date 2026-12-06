VERDICT: FAIL
CONTENT-HASH: d408b9a3e6bd7ef0

## Blocking
- exercises.json fy1-5-L2-09, option 10^7 feedback: "Tämä vaatisi vauhdin vain noin $0{,}03\,\text{km/h}$" is wrong. 180 km : 7,8·10^6 s = 0,023 m/s = about 0,08 km/h. Fix: "noin $0{,}08\,\text{km/h}$ eli $0{,}02\,\text{m/s}$" (the conclusion "much slower than walking" stays).

## Polish
- Option 10^3 feedback: "tulos 36 h on muunnettu sekunneiksi kertoimella 60" is imprecise (36·60 is minutes). Write "36 h kerrottiin vain luvulla 60, jolloin minuutit (2160) luettiin sekunneiksi".
- solutions.md Järkevyys: add that walking 36 h without rest is not realistic, so the result is an estimate of the model.
- Reason 4 feedback ("5 m/s") says it leads to 10^4 and gives 3,6·10^4 s; fine, but say that the mantissa 3,6 rounds up.
- kind "reasoning" is right here (reasons exist); no change.

## Checked
- Round 1 findings fixed: 10^7 now names a real error (36·3600·60 = 7,8·10^6), 10^3 a conversion error, 10^4 the car speed 50 km/h (180 km : 50 km/h = 3,6 h = 1,3·10^4 s), all arithmetic verified except the 0,03 km/h above.
- Reference 36 h = 1,3·10^5 s, mantissa 1,3 (R1 holds); 4…6 km/h gives 1,08…1,62·10^5 s, all 10^5 (R2 holds); the assumption 5 km/h is defensible.
- Level 2 fits: s = vt solved for t, a unit conversion, an assumption to choose; not the worked example, and unlike L2-02, L3-03 and the Voyager tasks.
- Reasons: t = sv (unit km²/h), direct sekunnit, and km/h read as m/s are real, nameable errors with consequences; the correct reason is stated in symbols.
- Solution has all seven parts, formula in symbols before numbers, with a range check.
- Situation first, question last; Finnish reads well; options are short and fit 360 px.
