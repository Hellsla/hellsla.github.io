VERDICT: PASS
CONTENT-HASH: 4067e4a36ef15701

## Blocking

## Polish
- inquiry.json siirto (hint 3, solution) and perustele model: the chain `490 g/kWh · 100 \\ · 10^6 kWh` is split by hand inside the factor `100 · 10^6`. Keep `100 \cdot 10^{6}\,\text{kWh}` on one row. This is layout only and does not affect the science.
- lesson.md Worked example, Result: "two significant figures like the emission factor 490 g/kWh" depends on the zero being a rounding zero. The aineisto solution says so; saying "rounded median" here as well would match it.

## Checked
- Compared inquiry.json path by path with the Finnish version, which passed: same activities, correct flags, answers, tolerances, mistakes, experiment setup (initial co2 420, vary co2, values 0/280/420/560, measure Teq, min 3), and every number in every string.
- Physics wording checked in English:
  - greenhouse mechanism: absorb and re-emit, part back down;
  - −18 °C given as the effective radiating temperature of a simple model, not a prediction;
  - 424 ppm (WMO 2025) is under half a part per thousand;
  - weather vs climate (30 years);
  - hydrogen burns to water;
  - biomass zero-combustion accounting stated as a convention;
  - wood releases as much CO2 per unit energy as coal, or more.
- IPCC AR5 WGIII Annex III medians, the bar chart (to scale, the same SVG as fi), and the ratios 68 and 41.
- Recomputed in one script with my own formulas: example 2,352 t → 2.4 t; wind 57.6 kg; aineisto 820 kg; virhe 43 200 g vs 300; siirto 49 000 t; wind 1200 t; trip 15.9 kg → 16 kg; exit ticket 120 g.
- Simulation (same sim.js, English strings from lang/en.json, checked in the 390 px capture):
  - the readout shows T = +15 °C warming and settling at +16 °C, which agrees with the model box and the koe-1 feedback;
  - the half-life of about two seconds (τ = 3 s) is stated;
  - the exaggerated absorption, the missing albedo and the missing water-vapour feedback are all stated.
- Every choice item has exactly one correct option. Each distractor's feedback gives the right reason.
- Scope: no radiative balance calculation and no FY3 formulas.
