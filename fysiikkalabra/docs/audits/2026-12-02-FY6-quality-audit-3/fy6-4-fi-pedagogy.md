VERDICT: PASS
CONTENT-HASH: d9d40ef1fdc0a822

## Blocking
(none)

## Polish
1. lesson.md "Sekakytkentä" and "Esimerkki" — Major — learn goal 3 ("ratkaisemaan sekakytkennän virrat ja jännitteet vaiheittain") has no worked example. The five steps are abstract, with no numbers, and the staged example is a plain two-resistor parallel circuit, close to the Pysähdy item with 12 Ω and 4,0 Ω. The student's first numeric mixed circuit is in the hints of the transfer task (hint 2 gives the formula, hint 3 the whole calculation). Fix: make the example a mixed circuit with the same seven stages (it can still end with the parallel check), or add a second staged example.
2. lesson.md "Jos sarjaan kytketty komponentti katkeaa… ainoa kulkureitti aukeaa" — Minor — "aukeaa" can be read as a new path opening, the opposite of the intended meaning. Fix: "ainoa kulkureitti katkeaa".
3. fy6-4-L3-01 and inquiry `siirto` — Minor — both are 12 V, a series resistor and two parallel resistors, with the same method. The level-3 task is not a step up from the transfer task. Fix: change L3-01 to something that needs more reasoning, such as a branch that breaks, or an unknown resistor found from the measured currents.
4. exit-ticket.json — Minor — the first question is a one-step sum, and neither question tests the core idea of how current and voltage divide (same current in series, same voltage in parallel). Fix: replace question 1 with a short series voltage-divider or "what stays the same" item.
5. inquiry.json `hook` question and photo caption — Minor — "mihin kaikkiin lamppuihin virta lakkaa kulkemasta, kun yksi lamppu sammuu" is clumsy. The caption says "kytkentätapa ratkaisee", although modern LED strings are often built differently. Fix: "Miksi yhden lampun rikkoutuminen sammuttaa koko valosarjan mutta ei jatkojohdon muita valaisimia?"

## Checked
- Prerequisites: fy6-3 Ohm's law plus the review item. The hook's question is answered by the theory and the optional reflection.
- Ennuste 1 and 2 can be refuted by koe-1 and koe-2. Each wrong option's feedback names its misconception ("virta kuluu", "paristo antaa aina saman virran"). The model values are labelled model values.
- The experiments lock mode, U and R1 and vary R2 only. The conclusion's model answer numbers are correct (20,0 mA, 90,0 mA).
- The Etsi virhe item has a real misconception, forgetting the inversion. The siirto mistake values 0,109 and 0,6 are correct.
- The checks test concepts (rinnankytkentä in the kitchen, voltage divider) and have an explain item with observable criteria.
- Exercises: 22 in all, with varied kinds (data, error, ordering, design). I recomputed L1-08, L2-03, L2-05, L2-06, L2-07, L3-03, L3-04 and L3-05 and they are right.
- The hero figure, the graph and the mixed figure were not opened; I judged them only from their aria-labels.
- Finnish: no errors found, and the glossary terms are used consistently.
- Workload: the optional items (kertaus, reflect, tarkistus-3) keep the core path close to one lesson.

## Scores
- 2 Conceptual clarity: 4 — the series and parallel explanations are sound, and the misconception on "current is used up" is handled. The "aukeaa" wording is a small flaw.
- 3 Pedagogical effectiveness: 3 — the prediction-experiment-theory path is strong, but the mixed-circuit goal is not modelled with a worked example (Major 1).
- 4 Exercise quality and variety: 4 — good variety and correct data. The L3-01 and siirto overlap is Minor.
- 5 YO readiness: 3 — qualitative and quantitative reasoning is present, but mixed circuits get little exam-style practice beyond one transfer task and one level-3 task.
- 6 Experimental reasoning: 4 — variable control and refutable predictions are good. Koe-1 asks for no total-resistance column, so series R = R1 + R2 is not tied to the data.
