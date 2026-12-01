VERDICT: PASS
CONTENT-HASH: d0c320ddc93985dc

Audit (full) of the lesson fy2-3 *Teho* (lesson.md, inquiry.json, exit ticket, lesson-answers.py, sim). Every number was worked out again with my own script (/tmp/claude-0/audit/recalc.py). All of them match: 27 lesson and inquiry values, the worked example (9,6 kWh, 1,92 €), the koe-1 and koe-2 answers (15 h, 30 min), the transfer task (21,9 kWh), the washing-machine check (800 W) and the exit ticket (43,8 and 36,5 kWh).

## Blocking
(none)

## Polish
- **Minor (definitions, B/C), lesson.md:10 and inquiry.json:30, :35.** The lesson says "Vedenkeitin muuntaa sähköenergiaa lämmöksi", "lampussa valoksi ja lämmöksi". The same kertaus feedback, and fy2-4's sim box, say "lämpöenergiaksi". FY2 may use *lämpöenergia* (guardrails), but heat is energy in transfer. Fix: write "lämpöenergiaksi" in these three places.

## Checked
- Definition P = ΔE/Δt. The text says the formula gives the mean power when the conversion is uneven, and it states the condition for P = E : t ("käy tasaisesti käynnistämisestä alkaen").
- 1 kWh = 3,6 MJ and kW·h = kWh are right. The text says clearly that kWh is energy, not power. The pysähdy items (360/120 kJ, 12 W, 6 kWh) are right. Olkiluoto 3 at 1600 MW equals 800 000 kettles.
- The bars figure is to scale (400:200:16 px = 2000:1000:80 W). In the E(t) graph, the 2000/1000/80 W lines end at 120/60/4,8 kJ at 60 s, and the slope triangle (40 kJ over 20 s) gives 2000 W.
- ennuste-1 has one correct option (15 h). The distractors are wrong and their feedback numbers are right (36 kJ < 54 kJ; 150 h gives 5,4 MJ).
- koe-1 changes only tB, with A, tA and B locked. koe-2 changes only tA. simState holds EA_kJ, EB_kJ and EA_kWh. The 390 px capture shows 540 kJ and 36 kJ at the start.
- The sim computes E = P·t. The graph is drawn to one scale and the slope is the power. The model box states the steady-power assumption and that a real fridge or a thermostat cycles on and off. The numbers are labelled model values.
- The `mittari` table (source: model) gives 1,6, 40 and 20 kJ per 20 s. The correct option is ΔE/Δt.
- virhe: 4500 kWh and 900 € against the correct 4,5 kWh and 0,90 €. tarkistus-1, check-sama-energia and check-kilowattitunti each have exactly one correct option, and the feedback is right.
- The figures 0,15 kWh (dryer) and 0,24 kWh (10 W for 24 h) in Yleinen virhekäsitys are right.
- Scope: no work, force or W = Fs. This matches the slot refinement.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Correct throughout; one wording inconsistency ("lämmöksi" / "lämpöenergiaksi") |
| 6 Experimental reasoning (physics: models, data labels) | 4 | Sim values labelled as model values, steady-power assumption stated, isolated variables; no uncertainty element (none needed for a model sim) |

Findings: Critical 0, Major 0, Minor 1.
