VERDICT: PASS
CONTENT-HASH: cb1fabf04cba5d81

## Blocking

## Polish
- inquiry.json:120 — "Lanka on piirretty mittakaavassa", but sim.js draws only the length to scale; the thickness is 3 + 12·A, not the real diameter (sim-spec.md says the same) — write "Langan pituus on piirretty mittakaavassa".
- lesson.md:76 — the formula block labels $U = RI$ "jännitehäviö johtimessa", but the paragraph presents it as Ohm's law for any ohmic component — label it "Ohmin laki".
- inquiry.json tarkistus-2 solution, Järkevyys — "0,86 V : 0,040 A ≈ 22 Ω" works out to 21,5 Ω — write "≈ 21–22 Ω" or use 2,21 V : 0,100 A.

## Checked
- One script with my own formulas: lamp 8,26 Ω, 0,182 → 0,250 A (×1,38); tangent 26,7 Ω against U : I = 12 Ω; koe 3 and koe 4 (2,50 / 5,00 Ω; 0,600 / 0,300 / 1,20 A); example 4,8 m (2,5 Ω/m); siirto 0,408 Ω and both mistake values; exit ticket 150 Ω and a quarter; kertaus 40 C. All match.
- tarkistus-2: a least-squares line through the origin gives 22,0 Ω; the origin has a stated physical reason; the fit wording follows the guardrail.
- Figure "curves", read back from its pixels: resistor 10 Ω; lamp points on the model (0,10 A at 0,448 V; 0,25 A at 3,0 V); dashed line at 12 Ω.
- ennuste-1 option figures match their options (×1,55 and ×2,8); exactly one option is correct, and each distractor's feedback names the right mechanism.
- Lamp model: I rises with U all the way (dI/dU = (0,4R + 0,6) : R² > 0); the cold-to-hot ratio of 12 is realistic; the text calls it a model, not a law.
- sim.js uses the lesson's three models; the adapter keys and simState.I match the experiments; the sliders reach every requested value; the largest current, 4,8 A, fits the 5 A axis. The koe-3 screenshot shows 1,200 A at 0,50 m.
- Each experiment locks everything except its varied parameter.
- Ohm's law is stated with its condition (constant temperature) and its limits (lamp, diode); "resistance is not the tangent's slope" is consistent throughout.
- The resistivity table matches handbook values; nichrome is 65 times copper. Energy wording: "sisäenergiaksi", never "lämmöksi".
- Ammeter in series, voltmeter in parallel; current drawn from + to −; the micro figure shows electrons drifting the opposite way.
