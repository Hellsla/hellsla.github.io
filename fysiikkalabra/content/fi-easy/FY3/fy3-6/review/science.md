VERDICT: PASS
CONTENT-HASH: 1f5176e2a26d53d4

## Blocking

## Polish
- lesson.md:160 — "Jos kappaleen lämpökapasiteetti on suuri, kappale lämpenee ja jäähtyy hitaasti" holds for the same heating or cooling power (C at this level) — optionally add "samalla teholla".
- lesson.md:111 — the beach explanation names c and the depth of heating; evaporation from the water also cools it (C, fine as is; the reflect task already asks for "muuta kuin ainetta").

## Checked
- Recomputed in one script: ennuste-1 (hiekka 26,8 °C, Q ≈ 8,5 kJ; vesi 44,0 °C, Q ≈ 30 kJ; C 160 and 838 J/K), ennuste-2 (40,0 / 55,0 / 63,1 °C, ratio 2,5), every option correct exactly once and every distractor's feedback right.
- Worked example: Q_v = 5656,5 J, c_m = 374,6 → 3,7·10² J/(kg·K); the 24,6 °C sensitivity (383) and the lossless copper result 24,62 °C; C_v 1257, C_m ≈ 75 J/K; symbolic solution before substitution, two significant figures justified by ΔT = 4,5 K.
- Etsi virhe: wrong formula gives 6,63 °C, Kelvin version also 6,6 °C (shift of 273,15 cancels), right answer 30,0 °C.
- Siirto: 29,09 kg; mistakes 220 and 21,3 reproduce the named errors; rounding to two figures by ΔT = 8,0 K.
- tarkistus-2: 890,6 → 891 J/(kg·K); mistakes 768 (ΔT 80 K) and 501 (masses swapped) right; C ratio 838/134 > 6.
- tarkistus-1 (4500 vs 838 J/K, mass ratio 50), check-c2 (35 °C; 65 °C for triple hot water), exit ticket (419 kJ; iron ≈ 9,3×), misconception (≈ 9,3× "lähes kymmenkertainen"), pysähdy items (1200 J, 40 °C).
- Q = cmΔT stated with "olomuoto ei muutu"; isolated vessel and neglected calorimeter heat capacity stated wherever the balance is used; ΔT same in K and °C; signs of Q and ΔT stated.
- sim.js implements T = ΣCT/ΣC, Q_body = Q_water with signs handled in both directions; exponential approach and τ = 1,5 s declared illustrative in the model box; simState gives Teq and CB for koe-1 and Teq for koe-2; both setups lock all but the varied parameter, initial values are reachable on the sliders/select.
- Figures: water–sand ΔT ratio ≈ 5 drawn to scale (800/4190 = 0,19); c-bars lengths to scale; calorimeter figure values match the worked example.
- Scope within FY3 central contents (aineen lämpeneminen ja jäähtyminen, kalorimetria); terms match the glossary and fy3-5 (heat as energy in transfer, ΔU = Q without work).
