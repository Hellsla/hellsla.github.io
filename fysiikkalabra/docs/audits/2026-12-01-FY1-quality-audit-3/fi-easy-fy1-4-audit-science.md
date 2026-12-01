VERDICT: PASS
CONTENT-HASH: 12818391684b0010

## Blocking

## Polish
- content/fi-easy/FY1/fy1-4/inquiry.json:94 — Minor (C): the distractor feedback extrapolates from the first raw point to "noin 63 g", but the correct option's feedback, Koe 2 and the model answer say about 61 g (my best b at k = 0,80: 61,3 g; free least-squares b: 62,3 g). The student meets two numbers for the same intercept. Fix: end with "noin 61–63 g, eli tyhjän lasin massan verran", or count from the line rather than from a raw point.
- content/fi-easy/FY1/fy1-4/lesson.md:235 — Minor: "Jännite mitattiin välillä x = 2…10" does not say which quantity is x and which is the voltage. The interpolation/extrapolation point still comes through. Fix: "Jännite mitattiin, kun x oli välillä 2…10".
- content/fi-easy/FY1/fy1-4/inquiry.json:453 — Minor (terms, guardrail "Measurement and data"): the criterion says "kulmakertoimen virhe on pieni", but the model answer says "suhteellinen virhe". The lukemavirhe is an error bound, and its effect on k is an uncertainty. Fix: "kulmakertoimen suhteellinen epävarmuus on pieni".

## Checked
- Recomputed in one script with my own formulas: the RMS deviation d for k = 0,30, 0,50 and 0,60 (0,76, 0,12, 0,44 m), the broken-line slopes, s/t, the glass data (61,3 g; 1,2 g), coffee min d at b = 80 (5,80 °C) and its residual pattern (+ at the ends, − in the middle), the kettle example (k 8,0, b 20, t 2,5 min; least squares 7,85 and 20,5; largest deviation 0,8 °C), the bike graph (15 km/h; mistakes 16,7 and 0,067), siirto (20 vrk; 25 and 16), tarkistus-2 (7,0 h; 8,3 and 5,5) and the exit ticket. All agree.
- Figures that say they are to scale: I scaled the pixels of scatter, slope, kettle and the bike SVG. Points, lines, P₁/P₂ and the 2,5 min marker all match.
- sim.js: d is the RMS deviation and the best line is least squares, as the `calc` box says. The model box says the data are example data and that only y has error.
- Koe-2 capture: simState gives aineisto 2, k 0,80 and b 0, with d = 61,35 g. Each experiment locks everything except the one parameter it varies.
- Prediction 1: the line through the origin has a physical reason (the cart was pushed from s = 0 at t = 0).
- Exactly one correct option in every choice item, and every distractor's feedback is right.
- The worked example states its condition (constant power, small losses), solves symbolically first and gives a real check.
- Extrapolation is flagged in the theory, siirto and tarkistus-2. The lesson says "yleensä", not "koskaan".

## Scores
- 1 Physics and mathematical correctness: 4/5. Every number recomputes. The three Minor findings are imprecisions with no wrong picture.
- 6 Experimental reasoning (physics): 5/5. Example data are labelled as such, and the fit criterion is explicit and correct. The lesson separates random scatter from a systematic pattern and lists the model's assumptions.
