VERDICT: PASS
CONTENT-HASH: eae5c3ea795510d6

## Blocking

## Polish
- lessons/FY3/fy3-9/lesson-answers.py — computes only check-c2 and kertaus; the other inquiry numbers (pred-1 5,00 J, pred-2 60,2 ml and 0,171 ml/K, exp-2 3,4·10⁻³, ruisku pV column and 168 kPa, virhe 250 kPa, siirto 1,07 l and its mistake 2,10 l, check-2 120 kPa and its mistakes) are not computed there — add them so the file covers every inquiry number (all are correct by my recomputation).
- inquiry.json check-2 solution, "Vastaus" — "$120\,\text{kPa}$, kaksi merkitsevää numeroa" leaves the trailing zero ambiguous — write $1{,}2 \cdot 10^2\,\text{kPa}$ or say that the zero is not significant.
- inquiry.json ruisku, feedback of "Mikään rivi ei poikkea" — "Riveillä 60, 50, 40 ja 20 ml se on noin 5040" is right ("noin" covers the 50 ml row's 5050); no change is needed for correctness.

## Checked
- One script recomputed every number: worked example (1,036 l, about 30 %, pV 80,8 kPa·l), misconception (1,04 l, 3,5 %), pysähdy (313/293 ≈ 1,07), kertaus (2020 N, 5,05 MN distractor), pred-1/2/3, exp-2 question (0,1706 ml/K, 1/293 ≈ 3,41·10⁻³ K⁻¹), ruisku (pV 5040/5050/5040/5430/5040, +7,7 %, 168 kPa), virhe (252,5 → 250 kPa), siirto (1,069 l, 2,10 l, 71 %), check-c2 (1,0999), check-2 (120, 108, 0,12), exit ticket (160 kPa). All agree.
- Exactly one correct option in each choice item; every distractor's feedback names the real error (Celsius ratios, 1/273 vs 1/293, leak vs heating, p/A, inverted ratio).
- Figure boyle-graphs (pV = 2000 kPa·ml): every point and curve vertex on scale within 0,5 px, in both (V, p) and (1/V, p); line end matches the slope.
- Figure absolute-zero: points 253–373 K on scale; V/T and p/T constant to 0,3 %; the dashed extension goes through the origin; the condensation limit is stated in the text.
- Conditions stated: fixed amount of gas, isothermal, total pressure rather than gauge pressure, thin gas for V ∝ T and p ∝ T, kelvins required.
- Micro model: the same speed and twice the hits per area on halving V (Ydinajatus, check-1, pred-1 feedback); for heating, more often and harder.
- sim.js: isothermal p = p₀V₀/V, isobaric V = V₀T/T₀, isochoric p = p₀T/T₀; the hit rate ∝ √T/V and the flash size ∝ v agree with p ∝ T/V. The calc box says the pressure comes from the formula, so the values are model values. The graphics change alters no physics.
- exp-1: mode and Tc locked, Vml varied over 20–100 ml (it covers 25/50/100 ml); `constant` gives pV in J (5,00 J). exp-2: isobaric mode locked, Tc −50…150 °C, `Vgas` and `VperT` in the adapter are correct.
- pV units: Pa·m³ = J, 1 kPa·l = 1 J. The formula section is named after Boyle's law.
- Scope: within FY3 "kaasujen tilanmuutokset", plus the experiment that verifies Boyle's law.
