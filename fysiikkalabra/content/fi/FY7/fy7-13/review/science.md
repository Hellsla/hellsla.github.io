VERDICT: PASS
CONTENT-HASH: dfc997926880ab2a

## Blocking

## Polish
- inquiry.json:284–285, `avoin-1` — in the one-slit mode the simulation now shows "Ensimmäinen tumma kohta: x = …", but the prompt asks for the value from the curve and the model answer says "luettu mallin kuvaajasta" — name the readout, and give its values (85,5, 34,4 and 16,5 cm); the ratios 2,5 and 2,1 stay.
- inquiry.json:104, `howto` — lists only the grating's readings — add the first dark spot of the one-slit mode.
- inquiry.json:106, `calc` — covers only the grating — add the slit modes: first dark spot b sin θ = λ; d is the slit separation. With wide slits the envelope shifts the peaks: at d = 9 µm, b = 4 µm, L = 2,00 m the readout gives x₂ = 29,2 cm, while the curve's peak is at about 26 cm.
- inquiry.json:19, hook — "tasavälisiä punaisia pisteitä": x = L tan θ gives growing gaps (300 lines/mm, 1 m: 19,9 and then 22,5 cm); equal spacing holds only at small angles — "lähes tasavälisiä", or drop the word.
- lesson-answers.py:46, 50, 81, comments — 42,34, 28,05 cm and 36,08° should be 42,35, 28,04 cm and 36,09°; the computed values are right.

## Checked
- Simulation change (dark-spot readout): x = L tan(asin(λ/b)) is the right single-slit minimum; the browser shows 85,5, 34,4 and 16,5 cm at b = 1, 2, 4 µm, equal to my own values and in line with the curve.
- Grating mode run at seven settings: θ₁, x₁, θ₂, x₂ and the number of maxima match own formulas; the "ohi varjostimen" and "maksimia ei synny" texts are right.
- Lesson and inquiry numbers, `mistakes` included, recomputed in one script: all agree within tolerance.
- Worked example: 11,20°, 647 nm; symbolic first; the tangent check (660 nm) is a real check.
- Mittaus: 533 nm (530–536 nm); first order 531 nm (526–536 nm).
- DVD 61,4° (no second order), sodium 36,1°: right model.
- Choices: exactly one correct each; distractor feedback physically right.
- Experiments: each isolates its varied parameter; `simState` gives every measured key.
- Figures: path-difference triangle, Young, setup, white-light angles and overlap (39–46 cm) agree with the text.
- Conditions stated (perpendicular incidence, kλ < d, coherence, normalised intensity); scope within FY7, thin films have their own chapter.
