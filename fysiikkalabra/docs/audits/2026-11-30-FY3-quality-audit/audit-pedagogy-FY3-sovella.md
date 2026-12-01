VERDICT: PASS
CONTENT-HASH: 2bcc336fe1b09523
Mode: audit (full)

## Blocking
None. No Critical issue found. The three tasks demand independent application: unfamiliar situations, source data, parts that rise in demand, and no heading or prompt that names the model.

## Findings
- **Major** — `tasks.json` fy3-s3 a) `answer` (value 10.3, tolerance 0.06): a student who leaves out the temperature correction, the very mistake the solution lists ("lämpötilan muutos jätetään huomiotta"), gets $4{,}0 \cdot 248/101 = 9{,}8\,\text{cm}^3$, only 4,7 % below 10,3, and passes the answer check. The criterion "kumpaakaan ei voi jättää pois" cannot be tested. Fix: tolerance 0,03 (this keeps 10,0 and 10,6 and drops 9,8).
- **Major** — `docs/coverage/FY3.md` "Aukot": the two gaps (Kokeellinen päättely: 2 p; graph construction: 2 p) are real, and these tasks do not close them. Kokeellinen päättely is only fy3-s1 e), 2 points, and the shared criteria `uncertainty` and `error_sources` are never used. Fix: give fy3-s1 e) 3–4 points, with a criterion that asks for the uncertainty of the tangent slope (reading 0,8–0,9 K/min gives roughly ±5 % in the power), or add a data-quality part to fy3-s2.
- **Major** — LOPS goals 3 and 4 (energy production and sustainable future; heat transfer and climate) get little demand. fy3-s1 touches solar energy only through calorimetry. Fix: let fy3-s1 d) or e) ask for a conclusion about collector design (insulation, selective surface), or replace the 2-point hyötysuhde part c) with a decision using the efficiency.
- **Minor** — `solutions.md` fy3-s1 b) "Kuvaajan lukeminen": the tangent passes "$(10\,\text{min};\ 28{,}5\,{}^\circ\text{C})$", but the table has $28{,}0$ at 10 min; a student may think a data value was misread. Fix: "tangentin piste, ei mittauspiste".
- **Minor** — variety: fy3-s1 e) and fy3-s3 d) are both "name two assumptions and their direction"; fy3-s1 and fy3-s2 are both power/latent-heat energy balances. Fix: in fy3-s3 d) ask for a decision (how much reserve) instead of another assumptions list.
- **Minor** — fy3-s2 `source_note`: "taulukkokirjoista" is a vague textbook-type source. Fix: name the MAFY table the values follow.
- **Minor** — fy3-s3 c) hands over the assumption ("Oleta, että ilma on yhtä lämmintä") that fy3-s1 and fy3-s3 b) leave for the student to choose; this is less independent. Fix: drop the sentence and let criterion 1 award the justification.

## Checked
- Solutions follow the seven steps, symbols first. Numbers checked: 237 W, 0,59, 118 W; 117 °C, 0,127 kg, 3,1 %; 248 kPa, 10,3 cm³, 14,7 l, 725 l, 36 min. All correct.
- Plausible traps are real: gauge versus absolute pressure (s2 a, s3 c), Celsius versus kelvin (s3 a), lung versus water temperature (s3 b).
- The rubric is specific; points go for reasoning, not for irrelevant detail. The workload is 15 points per task, which fits a 2 op course.
- The solution for s1 d) checks consistency (a limit near 80 °C).
- Task s2 d) rightly closes with the safety consequence.

## Scores
- 2 Conceptual clarity: 5. The rubric and common mistakes name real misconceptions.
- 3 Pedagogical effectiveness: 4. Parts rise in demand; variety is limited.
- 4 Exercise quality: 4. Strong tasks; one answer tolerance is loose (s3 a).
- 5 YO readiness: 4. Source data and multi-part structure resemble the exam; experiment and graph-making are thin.
- 6 Experimental reasoning: 3. Only 2 points and no uncertainty criterion in use.
