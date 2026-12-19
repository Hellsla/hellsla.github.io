VERDICT: PASS
CONTENT-HASH: dd2cd9568ecf251c

## Blocking
- none

## Polish
- inquiry.json tarkistus-3 model: "The filament of a light bulb obeys Ohm's law approximately, and its resistance grows as the filament heats up". The two halves pull against each other (left over from round 1). Fix: drop "obeys Ohm's law approximately" and keep the part about the resistance growing as the filament heats up, as lesson.md says it.
- lesson.md "An LED changes electrical energy into light": "green about 2.2 V" is true of older GaP green LEDs, but modern InGaN green LEDs run at about 3 V. A qualifier would do. Level C, optional.
- inquiry.json tarkistus-3 model: "(4.5 V − 2.0 V) : 1 Ω ≈ 2.5 A" takes the LED's voltage as 2.0 V at 2.5 A. At that current the voltage of a real LED would be somewhat higher. The model answer already says "of the order of", so this is C and needs no change.

## Checked
- New lesson.md sentence ("the voltage of the battery would be clearly above the threshold voltage … no resistor to take the extra voltage"): physically right. It agrees with Kirchhoff, U = U_D + U_int, with the tarkistus-3 calculation (4.5 V − 2.0 V) : 1 Ω and with the series-resistor paragraph. The round-1 contradiction ("almost the whole 4.5 V across the LED") is gone from both places.
- New tarkistus-3 model sentence ("the extra voltage was across the internal resistance of the battery and the wires"): it agrees with the lesson, criterion 2 and the 2.5 A estimate (×125 over 20 mA).
- sim.js diff 88e300b0a8..HEAD: only head() changed (a white under-quad, then the coloured quad; notch at 0.8 s). The models (isOf, iLed, ledPoint, uOpen, iPv, pvPoint), the constants, state() and the window.simState keys are unchanged. The 1280 px capture shows the current going from + to − and the arrowheads at full size.
- I recomputed with my own bisection. Red LED with 330 Ω: at 2/3/5/6/7/9 V, U_D = 1.77/1.85/1.90/1.91/1.92/1.94 V and I = 0.70/3.49/9.40/12.4/15.4/21.4 mA. At 5 V the components give 0.71/1.90/2.87 V. These agree with prediction 1, the conclusion and lesson-answers.py.
- Panel: maximum power point at 27 Ω, 4.98 V, 184 mA and 0.918 W. With 300 Ω the power is 0.118 W. U_oc(500 W/m²) = 5.72 V and η = 15.3 %. The 1 mA points (0.61/1.78/2.76 V) agree with the "rises from" values in the figure description.
- Worked example 200 Ω, 0.080 W, 0.040 W, 18.2 mA. Quick checks 150 Ω. Error-spotting item 350 Ω and 15.6 mA. Review item 200 Ω. Transfer task 24.76 W with mistakes 74.24, 99.0 and 1.56. Exit ticket 105 W.
- Experiments: each one locks everything except its varied parameter, and simState supplies the measured keys.
- Predictions and checks: exactly one correct option in each, and every distractor's feedback is right.
- Model limits are stated (leakage, breakdown, constant temperature, ideal source, model values), and the scope stays at the level of components.
