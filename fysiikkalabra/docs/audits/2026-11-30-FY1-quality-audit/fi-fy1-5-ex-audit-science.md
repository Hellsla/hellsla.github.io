VERDICT: PASS
CONTENT-HASH: 15b6140af100a90a

Audit (science, full), 2026-11-30. Not a gate report; science.md is untouched.

## Blocking
(none)

## Polish
- **Minor (significant figures)** solutions.md:179 (fy1-5-L3-04): "$1{,}3\,\text{m/s}$, kaksi merkitsevää numeroa kuten tiedoissa". The table gives 15.0, 30.0 and 5.0 (three figures), and the solution rewrites them as "15 m". 40,0 m / 30,0 s = 1,33 m/s. Fix: answer 1.33 (the tolerance 0,03 already accepts 1,3) and quote the data as in the table, or justify two figures.
- **Minor (answer precision)** exercises.json:99 (fy1-5-L1-09): `"answer": 2.9646`, but the solution answers "$3{,}0\,\text{km}$ … kaksi merkitsevää numeroa". The data carry two figures (2,0 s). Fix: `"answer": 3.0`, keeping the 4 % tolerance, which covers 2,96.
- **Minor (realistic data)** exercises.json:21 (L1-03, figure fy1-5/line-read). The "kävelijä" passes (8 s; 20 m), that is 2,5 m/s = 9 km/h, and the solution itself calls this "hidas hölkkä". Fix: call the person a hölkkääjä, or redraw the line at about 1,25–1,5 m/s.
- **Minor (figure contradicts task)** exercises.json:271 (L3-03): "Toinen lähtee … pyörällä". The illustration fy1-5/two-friends draws, and its description says, two people on foot ("toinen, joka pitää kiirettä"). Fix: draw the second friend on a bicycle and update the description.

## Checked
- One script recomputes all 22 answers: 110 m; 8,0 m/s; 60 s; 45 m; 3,5 m/s; 9,6 m; 2,5 m/s; 2,96 km; 210 m; 450 s; 2,4 km; 1,7 km; 18,04 m (least-squares 1,403 m/s, intercept 1,21 m); 17 m; 8,0 m; 3499 vrk → 3,50·10³ (4.6.2028); 41,6 h; 90 m; 1,33 m/s; 300 m/s. Every value matches answers.py.
- L2-07 follows the guardrails: relative uncertainty Δt/t, hand timing 0,2 s, the "vähintään" limit, and the 1,0 m case giving 16 %.
- L2-05 uses the guardrail sentence on fits, reads two points from the fitted line, and marks the extrapolation as a model value.
- L3-01: 1 AU ≈ 113 days, so "noin 110 vrk" is right. The constant-v model gives a time slightly too short, which is stated correctly.
- L3-02: the probe moves 0,015 AU and the Earth 0,03 AU during the round trip, both negligible, as stated.
- L2-08: the pick-back, pick-away, pick-vt and pick-distance figures match their descriptions. Exactly one option (C) is correct, and the feedback on the (t, v) and Δs confusions is right.
- L3-05: the 3,0 cm rise against 0,10 cm run, and the explanation of why the line cannot be vertical, are right.

## Scores
- 1 Physics and mathematical correctness: **4**. Every model and number is right; only rounding-reason and realism slips remain.
- 6 Experimental reasoning and data analysis: **5**. Noisy measured data are fitted and extrapolated with the limits stated, an uncertainty-based design task is included, and piecewise modelling is used.
