VERDICT: PASS
CONTENT-HASH: 2f325f392884a173

(Audit, full science review, round 1. Existing PASS report untouched.)

## Blocking
(none)

## Polish
- [Minor, B] inquiry.json `ennuste-2`. The prompt asks which method has the largest "elinkaaren päästöt tuotettua kilowattituntia kohti". The biomass distractor's feedback answers with "Kivihiilessä on hiiltä massaa kohti enemmän kuin puussa". That is true per mass, but it suggests the ranking comes from carbon content. Per unit of energy, burning wood releases more CO₂ than burning coal (IPCC 2006 default factors: wood about $112\,\text{g/MJ}$, bituminous coal about $95\,\text{g/MJ}$). Coal ranks above biomass only because of the convention the lesson itself explains: in the life-cycle factor, the CO₂ from burning biomass is counted as zero. Fix: say "IPCC:n elinkaarivertailussa" in the prompt. In the feedback, replace the per-mass sentence with "biomassan polton hiilidioksidi on vertailussa laskettu nollaksi (luku jatkuu taulukon alla)".
- [Minor, consistency] inquiry.json `ennuste-1`, the distractor "laskisi vain muutaman asteen": its feedback says "yhdessä ne nostavat lämpötilaa luonnollisen kasvihuoneilmiön kautta noin $33\,\text{K}$". The `tarkistus-1` distractor's feedback says "se nostaa lämpötilaa noin $33\,\text{K}$". Both present the figure as a measured effect, but lesson.md (Ydinajatus) warns that −18 °C "ei pidä lukea täsmälliseksi ennusteeksi". The correct option of `ennuste-1` already words it right ("Ero … havainnollistaa"). Fix: use that wording in both places.

## Checked
- Recomputed in one script, with my own formulas, every number in lesson.md and inquiry.json, and compared them with lesson-answers.py. All agree:
  - worked example: 2,352 t → 2,4 t; by wind 57,6 kg; ratio 41
  - aineisto 820 kg; virhe 43 kg (the student's 300 gives kWh²/g)
  - siirto 49 000 t; mistakes 0,049 t and 4,9·10¹⁰ g
  - perustele: 1200 t
  - tarkistus-2: 15,9 kg → 16 kg (inside the ±2 % tolerance); mistake 13,2 kg
- The IPCC AR5 WGIII Annex III medians in the table are correct (820/490/230/41–48/24/12/11–12). The emissions bar chart is to scale: 0,44 px per g/kWh, coal bar 361 px; the bar ratio of about 66 matches "noin 70".
- Greenhouse mechanism: the sunlight passes, the infrared is absorbed and re-emitted in every direction, and N₂/O₂ are inactive. The −18 °C is caveated as an effective radiating temperature. CO₂ 280 → 424 ppm (WMO 2025, under 0,5 ‰) is correct.
- Simulation: the settled values come from ECS 3 K with 14 + 3·log₂(c/280): 420 ppm → 15,75 ≈ +16 °C and 560 ppm → +17 °C; 1,1 °C (AR6) is consistent. The relaxation time constant is 3 s, a half-life of 2,1 s, matching "noin kahdessa sekunnissa". Emission ∝ (T/255 K)⁴ is qualitative and its limits are stated in `model`. The sim does not mislead.
- koe-1: varies only co2; `simState.Teq` gives −18/14/16/17 at the four levels. The correct option's feedback agrees with the readout (+15 °C now, rising towards +16 °C).
- Every choice item has exactly one correct option. The distractors are genuinely wrong, and their feedback is correct (kertaus, ennuste-2, koe-1, alkupera, muut-perusteet, virhe, kuljetus, check-c2, check-c3, tarkistus-1).
- Biomass accounting is stated as a convention, not a physical claim, in the theory, the summary and check-c2. Fuel CO₂ comes from carbon, and hydrogen burns to water (guardrail).
- FY2 scope: no FY3 radiative model. "lämpöenergia" and "muuttuu lämmöksi" are allowed in FY2 (guardrail).
- Exit ticket: 120 g; "noin 70-kertaiset" (820 : 12 ≈ 68).

## Scores
1 Physics and mathematical correctness: 4 · 6 (physics: models, data labelling): 4
