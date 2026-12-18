VERDICT: PASS
CONTENT-HASH: 60d4488eb57e5c83

## Blocking

## Polish
- lesson.md:141 — the light-trail photo under "Nopeus" is tied to nothing in the text (no moving-versus-position point, no question) and its caption only names the colours — either link it to the lesson (a long exposure adds up positions over time, so it is not a (t,x) graph) or drop it.
- inquiry.json (data, question.tolerance 0.03) — a student reading the fitted line at 18,5 m gets 1,44 m/s; check the tolerance is relative (about 3 %) or widen it to about 5 % so honest reading error is not marked wrong.
- inquiry.json (check-3, criterion 4) — "Käytän yksiköitä oikein: matka ja siirtymä kilometreinä" is not something the question asks, and a student who answers well can fail it — replace it with an observable criterion about the graph (rising part to the shop, falling part home) as in the model answer.
- lesson.md:154 vs glossary — the formula uses $v_\text{k}$ but the glossary term keskinopeus uses $v_{ka}$; use one symbol (MAFY's) in both.
- inquiry.json (hook) — the hook asks what the cyclist's graph looks like, but no prediction or experiment returns to it (the reflect prompt asks only "why is the displacement zero"). Add "piirrä vihkoon" to the reflect prompt, or let the student sketch it, so the opening question is answered by the student's own graph.

## Checked
- Path: prior knowledge is only s/t and axes; the cycle phenomenon, then retrieval, then three predictions with the sim, then theory. The slot's three goals (uniform motion, graphs from data, vector signs) are covered and nothing more.
- Predictions: each can be argued before the evidence and each of the three experiments can refute its prediction. Pred-1 gives B steeper than A (the sim tabulates xA and xB), pred-2 gives parallel lines with the same Δx, pred-3 gives a falling line. The wrong-option feedback repairs the misconception (position mistaken for velocity, a negative velocity thought impossible, a start position mistaken for a speed) and does not just restate the answer.
- Sim (captures #2–5, 390 px): picture and controls are clear, only labels and values sit on the canvas, the text sits in closed boxes, and speeds are not given, so the student has to compute them. Case 4 supports the displacement-versus-distance goal.
- Figures: the hero, displacement, round-trip, graph-slope and jogger figures are recognisable and uncluttered; the prediction graphs separate A and B by line style as well as colour; the options are shuffled.
- The worked example has seven stages, one step each, with the symbolic form before numbers and a reasonableness check by two routes.
- Data tasks teach fitting: the fitted line, two far-apart points, and a mistake for adjacent points that explains the cause.
- Exit ticket tests sign of Δx, graph slopes and distance versus displacement against average velocity; it matches the core idea.
- Finnish: terms match the glossary, the case after number plus unit is correct, and the reading level fits a 17-year-old. Phone captures show nothing clipped.
- Workload: three short experiments and two interpret tasks, about one lesson's work.
