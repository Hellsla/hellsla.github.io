VERDICT: PASS
CONTENT-HASH: 30e1de784f8879b3

## Blocking

## Polish
- inquiry.json:112,120 (lessons/FY3/fy3-1/sim.js) — Koe 1 barely shows what it asks: the bars rescale with mass (identical heights at 1, 10, 30 and 100 kg), the spring moves only 7.5→22.5 of 190 units from 10 to 30 kg, the G arrow is a sliver and the Moon stretch is almost zero — keep the bar scale fixed within an experiment and use a meter range suited to about 1–30 kg, or tell the student to compare the numbers, not the bar heights.
- lesson.md:97 — the card says "painovoima Maan pinnalla", but the lesson applies G = mg elsewhere and calls it "paino" — "Kappaleen paino taivaankappaleen pinnalla :: G = m g".
- lesson.md:99 — one dense paragraph mixes units, the FY1/FY4 justification and the table lead-in — split before "Kerroin on sama luku".
- inquiry.json:193 (johtopaatos) — the conclusion lands in the closed "Lisää tutkittavaa" box — mark it "core": true like exp-2.
- inquiry.json:45,120 (pred-1) — Koe 1 is visible and says "Testaa ennuste 1", but that prediction is optional and collapsed — make pred-1 non-optional, or start the intro "Tutki, miten paino riippuu massasta."

## Checked
- Path: retrieval, predictions, two one-variable experiments, theory, 7-step example, checks; opening question answered; scope matches the slot.
- Predictions precede evidence; model values can refute the wrong options and are labelled as model values.
- Option and check feedback names the specific misconception.
- Theory figures legible at 390 px, beside their text at 1280 px.
- Simulation moved in the preview (Maa 30 and 1 kg, Kuu 10, Jupiter 100): readout, spring and bars physically consistent; text wraps in the DOM readout.
- Lock and vary states in experiment captures are clear.
- Exit ticket tests proportionality and mass against weight.
- Workload fits one lesson; Finnish sound.
- checks.txt records "FAIL layout 390 px"; my rerun of check_layout.py --width 390 passed all three languages.
