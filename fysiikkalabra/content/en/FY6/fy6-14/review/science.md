VERDICT: PASS
CONTENT-HASH: 1d5463d4eb394318

## Blocking
- none

## Polish
- inquiry.json tarkistus-3 model — "The filament of a light bulb obeys Ohm's law approximately, and its resistance grows as the filament heats up" says two things that pull against each other — drop "obeys Ohm's law approximately" and keep the line about resistance growing with temperature, as lesson.md already has it.
- lesson.md "An LED changes electrical energy into light" — "green about 2.2 V" fits older GaP green LEDs; modern InGaN green LEDs run at about 3 V — a qualifier would do ("an ordinary green one about 2.2 V"). Level C, optional.

## Checked
- sim.js diff HEAD~1..HEAD: only drawing code changed (wire shadows, ceramic resistors, glow gradients, arrowheads, sun, cells, power rectangle, operating-point halo). isOf/iLed/ledPoint/uOpen/iPv/pvPoint, COMP, M_PV/ISC/UOC/I0, IMAX_LED, state() and the window.simState keys are byte-identical. Conventional current arrows go + to − in both pictures, and the LED's light arrows point outwards.
- I recomputed everything in one script with my own bisection: red LED 330 Ω at 2/3/5/7/9 V gives U_D 1.77/1.85/1.90/1.92/1.94 V and I 0.70/3.49/9.40/15.4/21.4 mA. Prediction 1's numbers (1.85→1.91 V, 3.5→12.4 mA, U_R ×3.55) and the conclusion's "<1 mA … >21 mA" all match.
- Panel: MPP at 27 Ω, 4.98 V, 184 mA, 0.918 W (continuous optimum 4.96 V, 0.918 W); 300 Ω gives 0.118 W; U_oc(500) = 5.72 V; 51 Ω at half light; η = 15.3 %. The hook's 1.2 W is indeed never reached.
- Worked example: 200 Ω, 0.080 W, 0.040 W, 0.12 W total, 18.2 mA with 220 Ω. Quick checks: 150 Ω, 200 Ω. Error-spotting item: 350 Ω, 15.6 mA. Transfer task: 24.76 W, the mistake values 74.24/99.0/1.56, 75 %, +5.5 %/−29 %. tarkistus-3: 2.5 A (×125). Exit ticket: 105 W.
- Figures to scale (I checked pixels): 10 mA at 0.70/1.90/2.90 V, 1 mA at 0.61/1.78/2.76 V ("rises from" 0.6/1.8/2.8); kenno I_sc 200/100 mA, U_oc 6.0/5.72 V; teho rectangle at 4.96 V and 185 mA, P peak 0.917 W; etuvastus bar 4.0 + 2.0 V in proportion; ex-kenno knee near 5 V.
- Experiments: each one locks everything except its varied parameter, and simState supplies UD, UR, I, Upv, Ipv, Ppv, Ik, Ut at the initial values (koe-5's I_sc and U_oc do not depend on the load).
- Predictions and checks: exactly one correct option each, and every distractor's feedback gives the right reason and the model's numbers.
- Conditions stated: breakdown in the reverse direction, leakage ignored, constant cell temperature, a constant-voltage source for the series resistor (constant-current drivers mentioned), and model values named as such.
- Scope: components only, which matches the LOPS clarification. The solar cell is the thematic study.
