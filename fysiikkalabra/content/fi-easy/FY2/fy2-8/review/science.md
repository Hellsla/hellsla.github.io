VERDICT: PASS
CONTENT-HASH: 8d8ea29fb9d79912

## Blocking

## Polish
- meta.json key_concepts, kasvihuoneilmiö: "Ilmakehän kaasut hidastavat lämpösäteilyn pääsyä avaruuteen" reads as if all the gases of the air do this. The lesson itself says that nitrogen and oxygen hardly absorb thermal radiation. Fix: write "Ilmakehän kasvihuonekaasut …".
- lesson.md Ydinajatus and the elinkaari pysähdy: "Elinkaari on voimalan koko ikä rakentamisesta purkamiseen" leaves out the extraction and transport of fuel. Adding "ja polttoaineen hankinta" would avoid the narrow reading.
- inquiry.json siirto (hint 3, solution): the chain `490 g/kWh · 100 \\ · 10^6 kWh` is split by hand inside the factor.

## Checked
- inquiry.json compared path by path with the Finnish version, which passed. Correct flags, answers, tolerances, mistakes and the koe-1 setup are identical: initial co2 420, vary co2, values 0/280/420/560, measure Teq, min 3. Every number in every string is identical too.
- The simplified wording keeps the physics:
  - greenhouse gases absorb thermal radiation and re-emit part of it downwards;
  - the radiative balance model is explained correctly (as much energy out to space as in from the Sun) and −18 °C is called the effective radiating temperature, not a prediction;
  - weather and climate are distinguished (30 years);
  - 424 ppm (WMO 2025) is less than ½ ‰;
  - hydrogen burns to water;
  - zero combustion CO2 for biomass is stated as an accounting convention;
  - burning wood releases at least as much CO2 per unit of energy as coal.
- IPCC AR5 table and bar chart are the same as in fi (to scale). The ratios 68 and 41 are right.
- Recomputed in one script with my own formulas:
  - worked example: 2,352 t → 2,4 t; with wind power 57,6 kg;
  - aineisto 820 kg; virhe 43 200 g vs 300;
  - siirto 49 000 t; wind 1200 t;
  - trip 15,9 kg → 16 kg;
  - exit ticket 120 g and ~70×.
- Simulation (shared sim.js; the fi-easy lang strings are the Finnish ones):
  - levels −18, +14, +16 and +17 °C as source values;
  - the start at +15 °C that warms towards +16 °C agrees with the model box and the koe-1 feedback;
  - a half-life of about 2 s (τ = 3 s);
  - the limits of the picture are stated.
- Every choice item has exactly one correct option, and each distractor's feedback is right.
