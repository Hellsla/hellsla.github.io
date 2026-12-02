VERDICT: PASS
CONTENT-HASH: c3652eb95de5c701

## Blocking

## Polish
- inquiry.json siirto (hint 3, solution) and perustele model — the chain `490 g/kWh · 100 \\ · 10^6 kWh` is split by hand inside the product `100 · 10^6`; layout only, science unaffected.
- lesson.md Esimerkki, Tulos — "kahden merkitsevän numeron tarkkuudella kuten päästökertoimessa 490 g/kWh" relies on the rounding zero that the aineisto solution states explicitly; a half-sentence ("pyöristetty mediaani") here too would match it.

## Checked
- Greenhouse mechanism (absorb and re-emit outgoing thermal radiation, part back down), the −18 °C described as the effective radiating temperature of a simple model, not a prediction (clouds, ice stated); same wording in theory, summary, checks, glossary and sim boxes.
- CO2 424 ppm (WMO 2025) = 0,42 ‰ < ½ ‰; climate defined against weather (30 years).
- IPCC AR5 WGIII Annex III medians (820, 490, 230, 41–48, 24, 12, 11–12) and the biomass accounting convention (combustion CO2 counted as zero, stated as a convention); ennuste-2's claim that wood releases as much or more CO2 per unit energy than coal holds (IPCC defaults ~112 vs ~95 t/TJ).
- Emissions bar chart is to scale (0,44 px per g/kWh; every bar within 0,5 px).
- One script recomputed every lesson-answers.py value with my own formulas: example 2,352 t → 2,4 t, wind 57,6 kg, ratios 68 and 41, aineisto 820 kg, virhe 43 200 g and the student's 300, siirto 49 000 t, wind 1200 t, trip 15,9 kg → 16 kg; all agree.
- Simulation: levels −18/+14/+16/+17 °C as stated source values; 14 + 3·log2(420/280) = 15,75 ≈ +16 °C; start at +15 °C and warming towards +16 °C consistent with koe-1 feedback; τ = 3 s gives half-life 2,08 s ("noin kahdessa sekunnissa"); exaggerated absorption and missing albedo and water-vapour feedback are stated.
- koe-1: one varied parameter (co2), nothing else to lock; simState gives Teq at every value; 0 ppm also removes water vapour, stated in intro, values and readout.
- Every choice item has exactly one correct option and each distractor's feedback is right (kertaus, ennusteet, koe-1, alkuperä, muut perusteet, virhe, kuljetus, checks 1–3).
- Exit ticket 120 g and ratio ~70; perustele model and criteria agree with theory and do not call wind emission-free.
- Scope: no radiative balance model or FY3 formulas; m = eE is FY2 level.
