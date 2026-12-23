VERDICT: PASS
CONTENT-HASH: 9f857abfff9a5128

## Blocking

## Polish
1. content/fi/FY3/fy3-8/inquiry.json (simulaatio, howto) — "Potentiaalienergian kuvaaja" is introduced without saying what the curve shows, and the red line's small shift has no reference on the canvas. — Add: "Käyrä näyttää parin potentiaalienergian eri etäisyyksillä. Se on jyrkempi lähekkäin kuin kaukana. Vertaa punaisen viivan paikkaa lämpötiloissa −30 °C ja 120 °C."
2. content/fi/FY3/fy3-8/inquiry.json (johtopaatos, criteria) — "Erotin mallin laskemat arvot mittauksesta" is not asked in the prompt. — Ask it in the prompt or drop the criterion. Four questions in one prompt are also heavy on a phone.
3. content/fi/FY3/fy3-8/inquiry.json (exp-1, measure) — The table records "Δl (m)", but the feedback and model answer use mm. — Record Δl in mm.
4. content/fi/FY3/fy3-8/inquiry.json (check-c2) — Repeats the "Pysähdy" hole question in Ydinajatus, so it tests recall. — Use a ring or a slit plate.
5. content/fi/FY3/fy3-8/inquiry.json (exp-1) — Δl comes from the formula, so linearity is built in (the model note says so). — A measured data set would test prediction 1 more strongly.

## Checked
- Round 1 blocking items are fixed: Bea's feedback now matches the graph, the howto explains how to read it, and exp-1 directs the student to it.
- sim.js: the mean distance rises with T on the asymmetric curve; lengths do not depend on speed.
- Path from prerequisites to the opening question and slot goals holds.
- Predictions, locked variables, reveal order and optional extras give a one-lesson workload.
- Option feedback names and repairs misconceptions.
- Theory figures, hole option figures and the 7-stage example are legible.
- Simulation readable at 390 and 1280 px; instructions and assumptions are behind named boxes.
- Exit ticket and checks match the lesson. Exercises not judged (separate review).
