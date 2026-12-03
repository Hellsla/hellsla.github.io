VERDICT: PASS
CONTENT-HASH: 0f4b3b36503527e7

Audit (full) of the lesson fy2-4 *Hyötysuhde* (lesson.md, inquiry.json, exit ticket, lesson-answers.py, sim). I worked out every number again with my own script (/tmp/claude-0/audit/recalc.py): the Sankey figures (5/95 J; 60 W→3+57 W; 10 W→3+7 W), the worked example (360, 324 and 36 kJ), kertaus (1800 J), ennuste-1 (24 kW; 15 and 45 kW), koe-1 (75 %), koe-2 (20 and 40 J), virhe (30 % against 333 %), siirto (250 W; mistakes 1250 and 15 000 W), tarkistus-2 (80 %; 20 and 125 %) and the exit ticket (70 %, 150 J; 50 and 150 W). All of them match.

## Blocking
(none)

## Polish
- **Minor (definitions, B/C), lesson.md:10, :34; inquiry.json:10, :11, :364, :386, :438.** Heat is named as a form that energy "muuttuu lämmöksi" / "lämmöksi joka leviää ympäristöön", and the figures label it "(lämpö)". The sim's model box (inquiry.json:113) says "muuttuvat pääosin lämpöenergiaksi". FY2 may use *lämpöenergia* (guardrails), and FY3 will teach that heat is energy in transfer. Fix: use "lämpöenergiaksi" in theory and feedback (a distractor may keep its words).

## Checked
- η = E_a/E_o = P_a/P_o. Where the power ratio is used, the steady-power condition is stated and derived (t cancels).
- The guardrail wording is present: η ≤ 100 %, "osa otetusta energiasta ei päädy määriteltyyn hyödylliseen käyttötarkoitukseen", and a resistance heater at practically 100 %. The text says the efficiency depends on what counts as useful and on the system boundary.
- The table values (5, 30, 90, 90, 25 and 20 %) are labelled typical. The lesson states that a petrol engine's efficiency depends on load. It also says that "valoteho" is a simplification of valovirta.
- Sankey figures: the useful and loss arrows add up to the input, and the pair figure draws equal light arrows with a 6:1 input ratio. The 5,0 cm / 4,0 cm example gives 80 %.
- ennuste-1 and ennuste-2 each have one correct option. The feedback is honest: the sim takes η as a given constant, so it cannot test the warming-up idea.
- koe-1 locks laite and Po (auto, 60 kW within 10–100 kW) and koe-2 locks lamppu and 40 W (within 10–100 W, step 5). t changes. simState holds Eo, Ea and Eh. The koe-2 capture shows 40 W, 400 J and 20 J.
- The sim's split() implements P_a = ηP_o and E = Pt. The arrows are drawn to scale (100·η px). The model box gives the constant-η and steady-power limits and mentions panel reflection.
- virhe, tarkistus-1 and check-patteri have exactly one correct option, and each distractor's feedback is right.
- Scope: one device only. There is no chain efficiency, no cmΔT and no Carnot limit.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Correct, conditions stated; only the "lämmöksi"/"lämpöenergiaksi" wording inconsistency |
| 6 Experimental reasoning (physics: models, data labels) | 4 | Model values and assumptions stated honestly; the engine experiment can only echo its input value (said in the text) |

Findings: Critical 0, Major 0, Minor 1.
