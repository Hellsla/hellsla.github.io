VERDICT: PASS
CONTENT-HASH: b30d96418838c078
Mode: audit (full)

## Blocking
none

## Findings (Critical / Major / Minor)
Critical 0, Major 0, Minor 6.

- Minor, inquiry.json exp-1 / simulaatio: the sim computes p from pV/T = vakio, and the theory curve is already drawn faintly in the graph before any measurement (howto: "haalea viiva on teoria"). The student's "verification" therefore confirms the program. The lesson says this openly (calc, pred-3 feedback, johtopäätös), so it is not blocking. Fix: hide the faint curve until at least 3 points are saved, so that pred-3 is tested by the student's own points.
- Minor, inquiry.json ruisku + slot skill "uuden sarakkeen laskeminen (1/V)": the task text offers "pV (tai 1/V)", and exp-1's table has pV but no 1/V column. The student is never made to produce 1/V values. The only demand is the free text in johtopäätös. Fix: ask for the 1/V column in ruisku as a numeric or ordered choice (e.g. "kolme ensimmäistä 1/V-arvoa"), and add a 1/V column to exp-1.
- Minor, inquiry.json exp-2 question: a single choice bundles two computations (ml/K and the relative share) and then asks where γ comes from. It links to the previous chapter well but is heavy for a core step, and the student's two numbers are never checked. Fix: split, or make the first part numeric.
- Minor, inquiry.json exit ticket: one calculation (160 kPa) only. It tests substitution, not the lesson's core idea (inverse proportion, graph, Kelvin). Fix: add one qualitative item, e.g. "Mitä kuvaajaa piirrät ja miksi?".
- Minor, lesson.md "Boylen laki voidaan todentaa kokeellisesti..." (about 150 words, procedure, reasoning and the 1/V method in one paragraph) and the Ydinajatus load (three processes, Kelvin, absolute zero) push the workload toward more than one hour with two core predictions and two core experiments. Fix: split the paragraph; mark pred-2 or exp-2's question optional.
- Minor, figure absolute-zero (capture fy3-9-fig-5-390): V is in litres (up to 3 l), while the lesson and the sim use 50 ml. The scale is inconsistent with the investigated gas. Fix: draw it in ml for 50 ml of air at 20 °C.

## Checked
- The hook question is answered (Boylen laki, the bag example with 1,0 l); the retrieval is optional and linked to the phenomenon.
- Predictions 1 and 2 are refutable by exp-1 and exp-2; the wrong-option feedback repairs the specific misconception (celsius ratio, "kovempaa", linear growth).
- Variables are locked and varied correctly in both experiments (Tc and mode locked in exp-1; mode locked and Tc varied in exp-2).
- The syringe data has a real outlier row (30 ml, pV 5430) and a reason (compression heats the air): authentic data reasoning, labelled as example data.
- The worked example has seven stages with one idea each, a symbolic solution and a pV check.
- check-c2 (celsius against kelvin) and check-3 (explain, with observable criteria) test concepts with misconception distractors.
- Finnish: no errors seen in the quoted text, and the case after number+unit is correct.
- 390 px: the sim, readout and table are legible (exp-1 capture); the prediction links are repeated twice, which is only cosmetic.

## Scores
- 2 Conceptual clarity: 4. The micro-model is tied to Boyle and the Kelvin treatment is clear; the paragraphs are dense.
- 3 Pedagogical effectiveness: 4. Good sequence and error analysis; workload at the upper limit.
- 4 Exercise/check quality (lesson tasks only): 4. Distractors are real; the exit ticket is narrow.
- 5 YO readiness: 4. Graph linearisation and a data outlier; the 1/V column is not enforced.
- 6 Experimental reasoning: 3. A model-only experiment with the curve shown in advance; offset by honest model/measurement labelling and the syringe data.
