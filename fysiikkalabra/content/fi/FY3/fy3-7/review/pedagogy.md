VERDICT: PASS
CONTENT-HASH: 8c7802a262788fc7

## Blocking

## Polish
- inquiry.json exp-1 and exp-2 `measure` — the table records only the durations tMelt and tBoil, which the sim shows at once as t = Q/P. The claim "the plateau stays at 100 °C" (pred-1, pred-3, the conclusion's first criterion) is never recorded. The student can reveal the predictions without pressing *Lämmitä*, so the temperature half of pred-1 can go untested. Fix: add a plateau-temperature measure that appears only after a run, or make the first line of the intro a required observation.
- inquiry.json pred-3 — the sim is built on Bea's model, so no experiment can separate the three explanations. The feedback says so honestly. Fix: reword the conclusion's criterion 3 so it asks for the "which explanation fits the duration data" step, and drop the claim that the sim supports Bea.
- inquiry.json check-2 solution, Järkevyys — the 20 °C starting temperature and the "pan's original amount of water" are not in the task, so a student could not derive them. Fix: say "jos vesi oli alussa 20 °C:ssa" explicitly or drop the second half of the check.
- lesson.md "Yleinen virhekäsitys" — three misconceptions in one paragraph (about 90 words). Fix: split into a three-item list.
- inquiry.json check-3 model answer — "lähes kymmenen kertaa vähemmän" compares steam with water only after cooling to 37 °C. Fix: state the assumed skin temperature in the prompt.

## Checked
- Learning path: prior knowledge (Q = cmΔT, Q = Pt) is retrieved in a retrieval item through the pan phenomenon. The Miksi question is answered in Teoria and again in the reflection. The slot's goals are covered (micro-model, s and r, weighing method in the example).
- Predictions are committed before the evidence (pred-1 can be refuted by the graph). Each option's feedback repairs its misconception and the right one names the evidence. Cem's thermometer-lag option is a good distractor.
- Worked example: seven stages, one step each, data marked invented. The reasonableness check (3,7 %, heat loss gives too large r) is correct and teaches.
- Figures (hero, micro-model, phase diagram, heating curve) are clear and legible in the 390 px captures and sit beside their paragraphs. The hero shows the Miksi question.
- Sim: plain controls, speed, lock and reset. The text behind its boxes. The 1280 px lab layout puts the sim beside the experiments with no empty column.
- Etsi virhe (Q = cmΔT with ΔT = 0) addresses the core misconception. Siirto has three progressive hints and real mistakes, and its numbers are right (188 W).
- Checks: concept, representation and explain, with observable criteria. The exit ticket tests the core idea (what the energy does at the plateau; which formula applies on which part).
- Finnish reads well and has the right cases after number+unit. The glossary terms (ominaishöyrystymislämpö, lämpenemiskäyrä, faasikaavio) are used correctly.
- Workload fits one lesson: the core path is pred-1, two experiments, conclusion and check-1; the rest is optional.
