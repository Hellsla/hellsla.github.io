VERDICT: PASS
CONTENT-HASH: fe1331a18e7deccd

## Blocking

## Polish
- inquiry.json pred-2 prompt — "kunnes hän pysähtyy pohjalle", but exp-2 (pieni kitka), which reveals it, still has about 143 J of mechanical energy at 16 s; only suuri kitka stops the skater (0,5 J left). Add "lopulta" or "(suuri kitka)".
- inquiry.json exp-2 correct feedback — "981 → 143 J, 0 → 838 J" holds only for t = 0 s and 16 s. Add "esimerkiksi hetkillä 0 s ja 16 s".
- inquiry.json virhe — the prompt does not say friction brakes, and regenerative braking stores energy chemically. Write "kitkajarruilla" (C as written).
- check-2 / "Energia muuttaa muotoa" — a bulb's infrared output counted as lämpöenergia is a fair FY2 simplification (C). Keep it.
- sim.js note "joulina" → "jouleina" (language).

## Checked
- Own RK4 (dt 0,5 ms, Eth as an integrated state) reproduces the model answers: exp-1 63/918, 862/119, 424/557 J; exp-2 mech 981→469→143 J, Eth 0→512→838 J (after largest-remainder rounding). The sum is 981,0 J for every μ.
- sim.js: the equation of motion for a bead on y = Hx²/L² with friction μmg is correct. Eth is integrated independently, so the constant sum is emergent. The limits are stated in `model`.
- Experiments: kitka and h0 locked, t varied. The keys Ep/Ek/Eth/Ekok exist in simState, and the slider's 0,5 s step reaches every suggested time.
- Figure "sailyminen" is to scale (0,16 px/J for every segment). The middle skater's height ratio is 0,375 = 300/800.
- Worked example 120 J: solved symbolically first, rounding justified, the check true (0,14 < 1/5).
- Data task 0,29 J: per-bounce losses ≈ 1/5 of the energy left. The mistakes are right.
- Siirto 335 kJ (ratio 3,9); check-2 2380 J → 2,4·10³ J; exit ticket 3,8 kJ.
- Each choice item has exactly one correct option, and the distractors' feedback is right. The heat wording follows the guardrails.
- Scope is FY2: no E_k/E_p formulas, work or Q = cmΔT.
- Hash fe1331a18e7deccd at the start and the end.
