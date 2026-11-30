VERDICT: PASS
CONTENT-HASH: 88f5953f2459f695

## Blocking
(none)

## Polish
- inquiry.json (virhe, prompt) — "laskee yläpäästään suljetun urkupillin perustaajuuden" is garbled — "Opiskelija laskee suljetun urkupillin perustaajuuden päässään. Pillin pituus on ..."
- lesson.md (Ilmapatsas putkessa, avoin putki) — "Putkeen mahtuu silloin taas n puolikasta" — "taas" is unclear to an S2 reader — "Putkeen mahtuu silloin n puolikasta aallonpituutta, kuten kielelle."
- inquiry.json (ennuste-1) — the prompt gives the fundamental (100 Hz), so a student can win by "kaksinkertainen" without the standing-wave reasoning. The experiment can still refute the wrong options (150 Hz and 50 Hz give about 1 mm), so this is not blocking. Optionally make the justification prompt ask "montako puolikasta aallonpituutta kieleen mahtuu?".
- sim at 390 px (fy5-13-sim-390.png) — the string picture is cropped at the left edge, so the vibrator is half hidden. It is not needed to answer, but the sim looks cut off.
- lesson.md (Ydinajatus) — one paragraph, "Aalto ja sen heijastus", is about 115 words and ends with an unexplained "Summa ei näytä etenevältä aallolta". Consider a short sentence that says what the sum does look like.

## Checked
- Learning path: prerequisites (v = fλ, reflection, superposition) are named with chapters. The hook question is answered by the experiments and the formulas, and the goals (nodes and antinodes, natural frequencies of string and pipe) are covered with no extras.
- Predictions: both can be refuted by the model (peak 16,7 mm against about 1 mm). Each wrong option's feedback repairs its misconception, and the right options name the evidence.
- Experiments: locked parameters, the varied quantity and min 3 are sensible. The sim shows the peaks emerging from the boundary conditions (the natural frequencies are not typed in), so it is not a simulation for show.
- Lesson form: the figures (superposition, nodes, string, pipes) are legible in captures 4–7 and come right after their paragraphs. Every formula has its symbols named. The example has seven stages with the check, and the steps are in order and follow the Finnish.
- Misconception section covers lambda = L and the 2f₁ mistake for a closed pipe. The transfer task (didgeridoo) has three hints and mistake feedback with real wrong values.
- Checks: the concept check has misconception-based distractors, the numeric check has mistake feedback, and the explain criteria are observable and match the question. The exit ticket tests the core idea.
- Selkeä suomi: sentences are short, terms (ilmapatsas, oktaavi, resonanssi) are explained at first use, and the glossary terms match. Numbers with units are in LaTeX.
- Phone: 390 px sim controls and readout are clear. The 1280 px lab layout puts the sim beside the experiments in one column of tasks.
- Not judged: the exercise set (reviewed apart).
