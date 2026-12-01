VERDICT: PASS
CONTENT-HASH: b40e06676a7685e1

## Blocking
(none)

## Polish
- inquiry.json hook and ennuste-1 — the hook already shows 740 → 370 → 185 MBq at 6 h steps, and the prompt itself defines half-life. Ennuste 1 (two half-lives, 1600 → 400) is nearly answered before the student acts. The correct option is also the only one with a worked reason. Fix: in the hook show only the 6 h value, or ask ennuste 1 for a non-integer number of half-lives (for example 30 s).
- inquiry.json ennuste-2 — it is revealed `after: koe-3` with min 2, but the comparison needs koe-2 (small sample) as well. A student can reach the reveal with koe-3 alone. Fix: set `after: ["koe-2","koe-3"]` if the schema allows it, or make koe-2 mandatory in the intro.
- inquiry.json tarkistus-1 — a single multiple-choice concept check covers one misconception ("ydin on vuorossa"). The other common error (everything decays in two half-lives) is only in ennuste-1 and the virhekäsitys box. Fix: add a short distractor of that kind to the exit ticket or to the first check if time allows.
- lesson.md "Eksponenttifunktion sovitus": the paragraph "Kuvan aineisto on simuloitu …" comes before its figure, which is fine. But "Ohjelman kerroin A … ei ole aktiivisuus" is an unmotivated aside for S2 readers. Fix: one more sentence on why (A is a count in 10 s, not decays per second), or drop it.
- Workload: 2 predictions, 3 experiments, an explain, the fitting task, an Etsi virhe item, 3 checks and the exit ticket make a full hour. The optional flags (kertaus, pohdi, virhe, tarkistus-3) keep the core path to the hour. Check that the core path (without them) is what the page advertises.

## Checked
- Learning path: random single nucleus → stable fraction → half-life → λ and A → fit with background. It follows the three slot goals (hajoamislaki, fitting, activity/λ/half-life/randomness), and the hook question is answered in the reflection and the conclusion.
- Predictions are gated on commitment and revealed by their experiments. Wrong-option feedback repairs the misconception with model values (399, 7–13 of 20, 0,489–0,509). Both predictions can be refuted: the sim's random draws really vary.
- Sim (390 px and 1280 px captures): the grid and the N(t) graph with the law dashed are legible and use LaTeX labels. Controls are locked per experiment. Text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys. The lead is under 30 words. The sim is beside the experiments at 1280 px.
- Variable control in koe-1/2/3 is clean: one varied quantity, the rest locked. Model values are called model values, not measurements.
- Theory is staged: pysähdy items after each idea, paragraphs under about 120 words, the table next to its text, figures with full alt text and no answer in the text.
- Worked example has seven staged steps. It differs from the exercise and sovitus tasks, and its reasonableness check is concrete.
- The sovitus task has a figure, a source note, the data in a copyable box, a fair 1 % tolerance, hints that escalate and mistake feedback that names the error (1/C, no B, literature value). The solution walks through principle, reading the graph and check.
- Etsi virhe has distractors based on real misconceptions, and the feedback gives the reason for each. The explain items have observable criteria.
- Finnish: terms match the glossary, difficult words (isotooppi, taustasäteily) are explained once, unit and number forms are in LaTeX.
- The exit ticket tests the core ideas (three half-lives; why +B).
