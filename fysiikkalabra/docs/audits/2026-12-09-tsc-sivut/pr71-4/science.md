VERDICT: FAIL

Scope: physics and factual claims in page-0 (Mission Control), page-1 (Flight Plan), page-2 (Mission Projects) and the figures they show (habitat.svg read in source). Style not judged.

## Blocking
1. **B1, class B (true only at a scale the question does not reach), Major.** "How do temperature and pressure change with height in a building or on a hill, and what does a payload need to record it?" Pressure works: it falls about 12 Pa per metre, so 20–50 m gives 2–6 hPa, which a BMP280-type sensor (about 0.1 hPa relative) resolves. Temperature does not. The atmospheric lapse rate is about 6.5 K/km, so 20–50 m gives 0.1–0.3 K. That is below what sun, shade, wind and sensor drift do to the reading. In a building, warm air collects near the ceiling, so it is often warmer higher up: the opposite sign, from a different mechanism. A student will "find" a relation that is noise or indoor stratification. Fix: keep pressure as the measured quantity, and ask the temperature half as a test (e.g. "…and is a temperature change with height detectable over that distance?"), or give the expected size (about 0.6–1 °C per 100 m outdoors). CanSat, which this project leads to, drops from about 1 km, where the temperature change is measurable.

## Polish (not blocking)
2. **B2** "What does the data show, and how reliable is a graph of it?" names no measured quantity, and snow/forest and hurricanes/coast are not comparable variables. Name one per place (e.g. snow-cover days or extent per winter, forest NDVI; sea-surface temperature, hurricane tracks or shoreline change). Wording is Pluris's idea: teacher's call.
3. **A3** "how would a settlement need to size its panels on Mars?" cannot be measured. It is a calculation from published data (sunlight at Mars about 590 W/m², about 43 % of Earth's; dust; sol 24.6 h). Students should know the second half is modelling. Indoors, the lamp distance confounds the angle effect.
4. **B3** "strongest for its mass": the load case (compression, bending, drop) must be defined on the project page.
5. **D2, D3**: "fast", "safe" and "better" need a metric (decision time and errors; resources delivered or unmet demand). Measurable once defined.
6. **CanSat** "A CanSat is a satellite the size of a drink can": it is a *model/simulated* satellite. It never reaches orbit; it is lifted to about 1 km and descends by parachute. Say "a model satellite".
7. **"What you work with"**: "mapping and delivery are studied in simulation" contradicts C3, a physical line-following cart.
8. **Habitat caption** "Project A1, Habitat Insulation": the A1 card is titled "Keep the habitat warm".
9. **Perseverance caption** "by combining 61 pictures" (Lac de Charmes, March 2026): newer than my knowledge, so not verified. Check the number against the NASA article. The alt text's "sun is low on the horizon" is unusual for a rover selfie; check it too.

## Checked and correct
- A1, A2, C1, C2, C3, D1: measurable with classroom data (cooling rate; logged T/light and in-range time; success rates; coverage vs time; detection/false-alarm rates). Physics sound.
- Mission D definitions (rules vs learned from data): a fair simplification.
- ISS caption and alt; Orientale "about 900 kilometres" (outer ring about 930 km, LRO mosaic).
- Habitat: the internal pressure pushes outward on the shell. Proposed regolith radiation shielding is right, and it slows heat loss.
- Astro Pi: ESA Education with Raspberry Pi Foundation, Python on Raspberry Pi computers on the ISS, Mission Zero and Mission Space Lab.
- Kennedy Space Center is about 1 h from Orlando.
- Earth–Moon–Mars route drawing: schematic, a level-appropriate simplification.

## Re-review 2026-12-09 (delta: Mission Projects texts in jaksot/transatlantic/jakso.json)
Read the changed strings in jakso.json itself.
- Item 1, B1: resolved. "How does air pressure change with height … and how small a change can your sensor detect?" Pressure falls about 12 Pa/m, which a classroom sensor can measure. The sensor-resolution part makes the student find the limit with data. Temperature is gone.
- Item 2, B2: resolved. "Pick one measurable quantity for each place, such as snow-cover days or a vegetation index". Polish: both examples suit Finland best; a vegetation index works for the Florida coast too, and a Florida example (e.g. sea-surface temperature) would help.
- Item 3, A3: resolved. It now says the second part is answered "with a model and published data".
- Item 5, C2/D2/D3: resolved. Steps in a simulation, errors and seconds, and "the amount left unused" are measurable.
- Item 6, CanSat: resolved ("a model satellite").
- Item 7: resolved. "Drone-style mapping problems are studied in simulation" matches C2 (simulation) and C3 (physical cart).
- Item 8: resolved on the Mission Projects page. Info, outside this review: Lesson 2 (unchanged, not under review) still says "project A1, Habitat Insulation".
- Item 4, B3 ("strongest for its mass"): unchanged. Still polish; define the load case on the project page.
- Item 9, Perseverance "61 pictures": already-merged text, listed by the coordinator as unverified. Not blocking.
No new physics error in the changed text.

FINAL VERDICT: PASS
