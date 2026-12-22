VERDICT: PASS
CONTENT-HASH: 28bd50fabb5a4d1b

## Blocking

## Polish
- lesson.md:250 — "The energy leaving an incandescent lamp is equal to the energy entering it" holds in steady operation (after the filament has warmed up); C at this level, but "when the lamp is lit steadily" would match the constant-power condition stated elsewhere.
- inquiry.json ennuste-2 feedback — "heat and infrared radiation" while the theory says "heat" only; consistent enough (infrared counted with the heat losses), C.
- inquiry.json koe-1/koe-2 — the experiments only confirm the model's arithmetic (constant eta); this is stated honestly in the intro and the model box, so it does not mislead.

## Checked
- One script recomputed every number (Sankey 5/95 J, lamp pair 60/10/57/7 W, worked example 360/324/36 kJ, retrieval 1800 J, ennuste-1 15/45/24 kW, ennuste-2 2/38/16 W, koe-1 600/450 kJ and 75 %, koe-2 400/20/800/40 J, virhe 30 % vs 333 %, siirto 250/1250/15000 W, check 80/20/125 %, exit ticket 70 %/150 J/50 W/150 W, 4.0:5.0 cm = 80 %); all agree with the text and lesson-answers.py.
- Definitions: eta = E_a/E_o = P_a/P_o with the constant-power condition stated and the time-cancelling derivation; efficiency limit and heater ~100 % per guardrails; losses = energy in a useless form, not lost.
- Scope: one device's efficiency and Sankey picture, no chain products, no heat-engine/Carnot, no Q = cmΔT; within FY2 notes.
- Worked example: symbolic first, conversions, two significant figures justified, real reasonableness check.
- Table values (5, 30, 90, 90, 25, 20 %) flagged as typical rounded values; load dependence of petrol engine and motor stated in the text, sim model box and spec.
- Simulation: split() implements P_a = eta P_o, E = P t, E_h = E_o − E_a; arrow thicknesses eta·100 px and (1−eta)·100 px as the calc box says; simState carries Eo, Ea, Eh; captures show koe-1 (60 kW, 600/150/450 kJ) and koe-2 (40 W, 400/20/380 J) at the initial conditions with device and P_o locked, only t varied.
- Figures lamp and pair drawn to scale by figures.py (1.6 px/W in the pair); captures match the stated numbers.
- Assessment: exactly one correct option in every choice item; every distractor's feedback names the right reason; numeric mistakes (25, 0.75, 1250, 15000, 20, 125) correspond to the described errors.
- explain model answers (johtopaatos, tarkistus-3) use model values and agree with the theory.
