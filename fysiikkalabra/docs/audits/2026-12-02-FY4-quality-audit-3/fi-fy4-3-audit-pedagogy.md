VERDICT: PASS
CONTENT-HASH: 51a92cdb314392cb

## Blocking

## Polish
- lesson.md "Kaksi tapaa rajata systeemi" — a whole subsection plus figure on system boundaries and internal forces goes beyond the slot ("ei vielä täydellisiä voimakuvioita") and is a heavy jump for a first-time reader; its sentence "vuorovaikutusparin voimia ei piirretä systeemin voimakuvioon" directly follows one saying F_BA is drawn on A's diagram, which reads as a contradiction — fix: cut the section to two sentences (or move it to fy4-5), or say "kun systeeminä on A+B, parin voimia ei piirretä".
- lesson.md `tug-of-war.webp` sits in "Liike jatkuu ilman voimaa" but shows a rope pull, and its caption does not tie to the first law; it teaches nothing there — fix: move it to the third-law section (rope pulls both teams) with a caption about the pair, or drop it.
- inquiry.json check-3 / model — "jännitysvoima $\overline{T}$" is used but the lesson never introduces tension or its symbol (only "naru vetää"); the optional "vastavoima" continuation is also easy to miss — fix: one sentence naming jännitysvoima in Ydinajatus, or word the prompt "johdon voima lamppuun".
- inquiry.json exp-1 question — the F·s = constant pattern is a good data task but is not tied to the first law and its reason (work) is unexplained; the prompt gives all three friction values, so the pattern can be found without using the table — fix: ask for the table's s values first and give F only for the new surface.
- inquiry.json pred-1 feedback — the wrong-option feedback quotes model results ("puulattiallakin 2,25 m", "12 m ... 3,0 m/s") before the student has run the experiment, so the evidence is partly given away — fix: name the idea only and leave the numbers for exp-1.

## Checked
- Learning path: prerequisite (constant velocity graph) fits; opening curling question is answered via sim, example and virhe; slot goals covered including example I.
- Predictions: pred-1 can be refuted by exp-1 (four runs, v0 locked, surface varied, frictionless run shows constant v); pred-2 is tested by the sensor graph (fig-2 legible, labelled, A and B mirror each other).
- Distractors in pred-1/2, check-1/2 and the virhe item are misconception-based with repairing feedback.
- Sim at 390 px: picture, graph and force diagram readable; texts behind Käyttöohje, Mallin oletukset, Laskennan selitys.
- Worked example staged in seven stages; diagram before equation; order principle, symbols, substitution is followable.
- Force diagrams: identify tagged on tasks, draw task (check-3) with model figure; solutions draw diagram first (siirto).
- Exit ticket tests first law and third law directly.
- Finnish and number+unit cases are correct in the text read; no glossary violations seen.
- Workload: two predictions, one experiment, one data item, example, one transfer, three checks: slightly heavy but about one lesson.

## Scores
- 2 Activities fit topic: 4. Predictions refutable, data emerges from sim; the F·s question is only loosely tied to the law.
- 3 Lesson form: 4. Figures well placed and staged example; unrelated tug-of-war photo and the systems subsection add load (Minor, Major for scope).
- 4 Exercises/checks/exit: 4. Strong checks and exit ticket; tension symbol unintroduced (Minor).
- 5 Finnish: 5. No errors found (Minor: painovoima vs paino in the formula label).
- 6 Phone usability: 4. Sim and graphs fit at 390 px; text under sim controls slightly long (Minor).
Findings: systems subsection Major; the other four Minor.
