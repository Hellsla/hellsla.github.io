VERDICT: PASS
CONTENT-HASH: 289d87956b6d5e10

## Blocking
None.

## Polish
- inquiry.json:146 — the experiment table shows the source values as −18,0 and so on, with one decimal, though the model box calls them rounded "about" values — show them as whole degrees (C).
- lesson.md:111 — "Polttoaine on kaivettava tai kerättävä" leaves out drilling, named for gas later — "hankittava" (C, repeated).
- inquiry.json:36 — "Kemiallinen energia muuttuu lämmöksi"; the correct option of the same task says "lämpöenergiaksi" — use that here too (C).
- lesson.md:111 and 116 — the life cycle is explained as the plant's age only, while the text around it rightly counts materials and fuel too — "kaikki vaiheet materiaaleista ja polttoaineesta purkamiseen" (C).
- inquiry.json:120 — from +16 °C to −18 °C the reading says −18 °C but stays "jäähtyy" until about 20 s at normal speed, and the student is told to wait for settling — mention the fast speed or widen the sim's 0.05 °C limit (C).

## Checked
- Full review: lesson.md, inquiry.json, lesson-answers.py, exit ticket, sim-spec and sim.js read.
- Numbers recomputed in one script from the task data: example 2.352 t, wind 57.6 kg, ratios 40.8 and 68.3, 820 kg, 43.2 kg, 49 000 t, 1200 t, 15.9 kg, 120 g; all agree, as do the mistake values.
- Radiative balance gives about −18 °C (albedo 0.29); the text says what the value is and that it is no exact prediction.
- Settled temperatures: 14 + 3·log2(c/280) gives 15.8 °C at 420 ppm and 17 °C at 560 ppm, as in the sim (+16, +17).
- Simulation run in the preview: four levels settle at −18, +14, +16 and +17 °C; half the difference goes in about 2 s; the initial-state button restarts at +15 °C.
- The experiment varies only the gas level; that level 0 also removes water vapour and methane is said, and that the sim does not calculate temperatures.
- Mechanism (absorption, re-emission in all directions, slower escape) is the same in theory, options, feedback, model answers and sim.
- CO2 graph points agree with NOAA annual means (from memory, not looked up) within 0.6 ppm; emission bars are to scale.
- Every choice has exactly one right option; biomass accounting and its limits agree throughout.
- Hash the same at the start and at the end.
