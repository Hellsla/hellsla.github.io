VERDICT: PASS
CONTENT-HASH: 06067f5cad338e38

## Blocking
(none)

## Polish
- lesson.md "Jousen potentiaalienergia" — "Siksi työ on $(x, F_\text{v})$-kuvaajan ja $x$-akselin välissä oleva kolmio." Työ ei ole kolmio — fix: "Siksi työ on kuvaajan ja $x$-akselin välissä olevan kolmion pinta-ala."
- lesson.md "Kaava: Harmoninen voima" — the paragraph after the formula is long (k, sign, magnitude, stiffness, car vs toy, validity) — fix: split the validity limit ("Laki pätee vain, kun...") and the car/toy comparison into their own short paragraph.
- inquiry.json pred-1/pred-2 — both are answerable by everyday sense, and the correct-answer feedback quotes sim numbers a student can only have after the experiment; that is fine, but pred-2's three plausible distractors (10 / 2,5 / 3,5 N) are weakly misconception-based (3,5 N is a guess). Fix: replace 3,5 N with 7,5 N (additive thinking: 2,5 + 5) and name that in its feedback.
- inquiry.json simulaatio — the sim computes the very formulas being predicted (F = -kx); its value is the sign and the graph/triangle, not the arithmetic. State this focus in `howto` ("katso nuolten suuntaa ja kolmiota") so the student does not just read numbers.
- lesson.md example "Järkevyys" — "venyy senttimetrin noin 4 N:n voimalla" reads oddly; fix: "venyy yhden senttimetrin, kun voima on noin 4 N."

## Checked
- Learning path: prerequisite fy5-7 recalled, goals (F = -kx, direction, k from slope, E_p = ½kx²) all covered and no more; the hook's two questions are answered in the experiments and revisited in reflect.
- Predictions precede evidence; exp-1/exp-2 vary only x with the spring locked, min counts match reveal; each can refute its prediction (sign table, 2.5 / 5 / 10 N, energy 4x).
- Newton-3 pair (hand/spring) taught with its own figure, an Etsi virhe item, an exit ticket question and a distractor-based check: the common misconception is repaired several times.
- Figures (suunta, pari, kulmakerroin, pinta-ala, esimerkki) are next to their paragraphs and legible at 390 px; pinta-ala figure gives the 4E_p picture clearly with orange meaning plus label.
- Worked example is staged (known, principle, formula, units, substitution, result, sense check) and differs from the exercises' siirto (flipper speed).
- Siirto has three progressive hints and unit-slip mistake feedback; solutions explain principles.
- check-3 draw task has observable criteria and a model answer; exit ticket tests the core ideas (slope = k, sign-free energy, force pair).
- Phone: simulation, controls and readout fit 390 px; at 1280 px the sim sits beside the experiment text.
- Finnish: terms match glossary; case after number+unit correct (5,0 N:n voimalla); reading level suits fi-easy.
- Workload fits one lesson (core: 2 experiments, optional exp-3).
