VERDICT: FAIL
CONTENT-HASH: 3cfc3db5088394e2

## Blocking
- lessons/FY3/fy3-1/sim.js:32-33 (also 62, 68); content/en/FY3/fy3-1/inquiry.json:116,124 — the force meter barely responds in the range the lesson uses. Full scale is 2480 N. At the locked 10 kg, spring stretch is 1 / 8 / 19 px (Moon / Earth / Jupiter) and the arrow 3 (floor) / 4 / 11 px on a 600 px canvas, about 0.6 of that on a phone. Moon and Earth look the same, the arrow is a red speck on the weight, and the 500 N labels cannot be read for 16 or 98 N. The student is told to follow both, and the hook says the spring stretches "much less" on the Moon; only the bar chart shows it. Fix: keep one fixed scale but make it much finer, e.g. slider 1–30 kg, full scale 750 N, ruler labelled every 100 N; the arrow still starts at the weight but must stand out from it. Update sim-spec.md and check the Finnish pages, which share the sim.

## Polish
- content/en/FY3/fy3-1/inquiry.json:197 — the core conclusion is folded under "More to investigate" — mark `johtopaatos` `"core": true`.
- content/en/FY3/fy3-1/inquiry.json:49,124 — the visible Experiment 1 says "Test prediction 1" and links to a prediction folded as optional — make `pred-1` visible, or word the intro so it works without it.
- content/en/FY3/fy3-1/lesson.md:99 — the paragraph under the formula is a wall of text on a phone — split before "The factor is the same number" and before "Elsewhere g is different".

## Checked
- Opening question is answered in the Weight section; slot goals met, no FY4 content taught.
- Predictions precede evidence; experiments vary one quantity and lock the other; bar chart and tables can refute each wrong option.
- Model values are labelled as such; example data is labelled.
- Option feedback in retrieval, predictions and checks repairs the misconception.
- Worked example is staged in seven steps and does not disclose a later task.
- Theory figures are legible at 390 px; graphs are clear with labelled lines.
- Transfer task, its hints and mistake feedback are followable; exit ticket tests the core ideas.
- One-lesson workload with optional items folded; 390 px captures show nothing clipped.
- Exercise set not judged (reviewed apart).
