VERDICT: PASS
CONTENT-HASH: d454ef7be6e7c296
EXERCISES-HASH: f6e0c13fb90edba1

Audit (full), science reviewer, fy2-4 *Efficiency* (en): the lesson, inquiry, simulation and exercise set. Every number was recomputed by my own script (/tmp/claude-0/audit/fy24.py en). All exercise answers agree with answers.py and exercises.json, and all lesson and inquiry numbers agree with lesson-answers.py. The packet says check_lesson.py had not been run for this language, so no deterministic result supports this report.

## Blocking
(none: no Critical or Major finding)

## Polish
- [Minor] lesson.md:165 "The energy leaving an incandescent lamp is equal to the energy entering it: $3\,\text{W}$ of light and $57\,\text{W}$ of heat make $60\,\text{W}$". The same appears in inquiry.json:442 (tarkistus-3 model: "No energy is lost: 3 W + 57 W = 60 W"). Both call a sum of powers "energy". Suggested fix: "the power leaving … equals the power entering", or "every second, 3 J of light and 57 J of heat …".
- [Minor] exercises/solutions.md:219 (L3-04): "The useful energies of cars of similar size are almost equal … because both have to drive the same distance". The task never says the cars are of similar size, and 15 vs 13 kWh is a 15 % difference. Either add "samankokoiset autot" to the task, or justify with "both do similar work against air resistance and rolling resistance over the same distance".
- [Minor] exercises/solutions.md:113 (L3-02): "Answer: $2083\,\text{s}$ or about $2.1\cdot10^{3}\,\text{s}$, two significant figures". The answer is given first with four figures. Lead with 2,1 · 10³ s (about 35 min).
- [Minor] exercises/solutions.md:49 (L1-05): "Most of the energy of the panel becomes heat". The simulation's model box correctly says part of the radiation is reflected. Suggested fix: "most becomes heat or is reflected".

## Checked
- Lesson: Sankey figures 100 J → 5 J + 95 J; 60 W / 10 W for 3 W of light (ratio 6, figures to scale); kettle example 360 kJ, 324 kJ, 36 kJ with the right sig-fig reasoning; the 4,0 cm : 5,0 cm example gives 80 %. The table values are labelled as typical, and the load dependence of the petrol engine is stated.
- The efficiency definition, ≤ 100 %, the heater at almost 100 % and the "what is useful depends on purpose" point all follow the guardrails. The condition "constant power" is stated where η = P_a/P_o is used. Luminous flux is noted as the better measure.
- Inquiry: retrieval 1800 J (distractors 90, 2,0, 0,50 explained); koe-1 gives 600/150/450 kJ and the loss share 75 %; koe-2 gives 400/20 and 800/40 J, which is 5 %; transfer 250 W (mistakes 1250 and 15 000 W); check 80 % (mistakes 20 and 125 %); Etsi virhe 330 % vs 30 %; the exit ticket gives 70 %, 50 W / 150 W. Each choice item has exactly one correct option.
- sim.js implements P_a = ηP_o, E = Pt, with arrows η·100 px. simState gives Eo, Ea and Eh. Both experiments lock the device and P_o and vary t, and their initial values lie inside the slider ranges. The model box says the efficiency is an input, so koe-1 confirms the model value, not a real engine; this is stated honestly.
- Exercises: L1-09 uses H = 40,6 MJ/kg, the value in docs/mafy-arvot.tsv (VERIFIED), giving 78,8 %. The grid figure (figures.py) is 8 squares wide, split 2 + 6, giving 25 % and 180 J. In L2-06 the row ratios are 0,80 / 0,787 / 0,798 / 0,792; their mean, 79,4 %, is within the 3 % tolerance. L3-04: 53,3 kWh / 17 kWh = 3,14. L3-05: 6,89 kWh and 1,38 €; the row ratios E_h/E_o are about 0,70.
- The hash was the same at the start and the end.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | All numbers right, conditions stated; small energy/power wording slips |
| 4 Exercise quality (physics) | 4 | Correct and varied; one unstated "similar cars" premise in a model answer |
| 6 Experimental reasoning (physics) | 4 | Model values labelled, data tasks with scatter read correctly; the sim cannot refute prediction 1, which the text says openly |
