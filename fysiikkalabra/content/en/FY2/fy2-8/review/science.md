VERDICT: PASS
CONTENT-HASH: e200fecd2c184bfc

## Blocking

## Polish
- inquiry.json `siirto` hint 3 and solution, and `perustele` model — the chain is split by hand inside one product (`490 g/kWh · 100 \\ · 10^6 kWh`), so a row ends on a bare factor; write `100 \cdot 10^{6}\,\text{kWh}` on one row (or `10^{8}\,\text{kWh}`) and let mathlayout wrap it.
- lesson.md:98 — "without it the water in the oceans would be frozen" is stated flatly right after saying −18 °C is not an exact prediction; "would very likely be frozen" keeps the two sentences consistent.
- inquiry.json `ennuste-2` prompt — the sentence on biomass being counted as zero has nothing to do with the coal/wind question; it belongs only in the feedback (where it already is).

## Checked
- Recomputed every lesson and inquiry number in one script (worked example 2.352 t → 2.4 t, wind 57.6 kg, ratios 68 and 41, 820 kg, 43 200 g vs. 300, 4.9·10⁴ t and the 0.049 t slip, 1200 t, petrol 7.2 l → 230.4 MJ → 15.9 kg → 16 kg, the 13.2 kg slip, 8× distance): all agree with lesson-answers.py and the text.
- Emission table matches IPCC AR5 WGIII Annex III medians (coal 820, gas 490, dedicated biomass 230, PV 41/48, hydro 24, nuclear 12, wind 11/12); the biogenic-CO₂ accounting assumption is stated and its limits said.
- Bar chart is to scale (0.44 px per g/kWh; coal 361, gas 215.5, biomass 101, nuclear 5.5 px); "about 70 times" consistent.
- Petrol 32 MJ/l and 69 g/MJ (IPCC default 69.3 t/TJ) are realistic; the task correctly says CO₂ from burning, not CO₂-eq life cycle.
- Greenhouse mechanism: transparency to sunlight, IR absorption and re-emission, N₂/O₂ not absorbing; −18 °C framed as the effective radiating temperature of a simple model (my check: −18.6 °C with albedo 0.3); 424 ppm = 0.42 ‰ correct.
- Sim levels: −18, +14, +16 (14 + 3·log₂1.5 = 15.8), +17 (ECS 3 °C) match the model box; start at measured +15 °C and still warming; time constant 3 s → halving 2.1 s as `calc` says; the exaggerated absorbed share and the omitted reflection/water-vapour feedback are disclosed.
- koe-1: varies only `co2`, simState gives `Teq` at every listed value; the question's correct option and each distractor's feedback are right.
- Every choice item has exactly one correct option; distractor feedback correct (incl. wood releasing as much or more CO₂ per unit energy than coal).
- Scope: no radiative-balance calculation (deferred to FY3 by name), no FY3 formulas; m = e·E with units carried through.
- Exit ticket, summary, misconceptions and model answers say what the theory says.
