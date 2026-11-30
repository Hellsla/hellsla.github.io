VERDICT: PASS
CONTENT-HASH: f497f75d330ab4b2

## Blocking

## Polish
- lesson.md:135 — "Verrataan kuuman lähteen ja kylmän ympäristön lämpötilaeroa kuuman lähteen lämpötilaan": the ratio (T₁ − T₂)/T₁ only makes sense with absolute temperatures, and "voi muuttaa" gives an upper limit, not what a real machine reaches (C at this level). Fix: add "kelvineinä" to the sentence.
- inquiry.json johtopaatos model — "η = 100/650 ≈ 15 %". The sim's readout rounds it to 15 %, so this is consistent. "≈ 15,4 %" would match the three-figure data better.
- inquiry.json johtopaatos model — "Malli on kitkaton, joten todellisen koneen hyötysuhde on pienempi." This is true, but it leaves out that a real engine's cycle also differs from the model's cycle. Fix: "myös siksi, että malli on kitkaton".

## Checked
- I recomputed every number in one script with my own model: pysähdy 1,0 kJ, kertaus 250 J, pred-1 300 J (and 200 J at Q = 500 J), exp-1 400 J, ΔU = 600 J and the mistakes 600 J and 400 000 J, exp-2 B Q₁ = 650 J, Q₂ = 550 J (300 J isochoric + 250 J isobaric), W = 100 J, A Q₂ = 500 J, W = 0, the worked example 0,380/310 MW and 0,880/60 MW, the suunnittele task 800 MW with the mistakes 2000, 1250, 941 and 667 MW and the pump balance 60/180/120 MW, siirto 22,5 MW, check-2 450 J, check-c2 2,0 kWh and ε = 3,0, virhe 360 J, the exit ticket 100 J and 18/42 kW. All agree.
- sim.js uses the monatomic ideal gas U = (3/2)pV. The phase heats are right: (5/2)pΔV isobaric and (3/2)VΔp isochoric. The net work (p₁ − p₂)ΔV equals Q₁ − Q₂ and the energy that lifts the weight. η is in simState only for a finished cycle.
- Experiments: exp-1 locks how the piston returns and varies Q. It records dV and dU from simState in phase `ylhaalla`, and the value of `paluu` matches the select option. exp-2 locks Q and p₂ and varies only how the piston returns. The measured keys Q1, Q2, W and eta exist.
- Sign convention: ΔU = Q + W with W the work done on the gas, and W = −pΔV for expansion. Theory, kertaus, virhe, summary and sim calc all use it.
- Every prediction and check has exactly one correct option. Each distractor's feedback gives the right physics, with model values called model values.
- Guardrails: the second law is stated qualitatively and no cycles are calculated, which fits the slot note. The lämpökerroin is kept apart from efficiency. Electrical efficiency and total CHP efficiency are kept apart. The resistance heater's energy is internal energy that is transferred as heat, with no "lämmöksi" except in a wrong option.
- The energy-flow figures, as their labels state: 60 = 24 + 36 and 60 = 20 + 40 (proportions as described). The (V, p) figure is a schematic.
- Worked example: solved in symbols first. The significant figures follow the three-figure MW data.
- Scope: W = pΔV, the first law and efficiency fit FY3's central contents. Nothing from FY4 appears.
