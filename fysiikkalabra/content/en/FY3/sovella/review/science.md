VERDICT: PASS
CONTENT-HASH: f730084f92f76f45

## Blocking
None.

## Polish
1. s2 d, solutions.md and the answer in tasks.json: 4190 · 17 : (2.26 · 10^6) = 0.0315, which rounds to 0.032, not 0.031. The final answer (about 3 %) and the tolerance are unaffected.
2. solutions.md, s3 d: the conclusion has run on from the temperature assumption, and the model answer gives no overall judgement of shorter or longer, although the task asks for one.
3. solutions.md, s3 c: stray bracket, "(part d) estimates".

## Checked
- Read in full: every task, rubric and solution, answers.py, figures.py and the figure description.
- Recomputed in one script from the task data; all agree with answers.py:
  - s1: 237 W (229 W from the first 5 min), 0.594, loss 118.7 W.
  - s2: 117.0 °C, 0.127 kg (0.130 with r at 117 °C), 0.0315, about 70 l of steam.
  - s3: 10.3 cm³, 14.7 l, 36.3 min, 89 min at the surface.
- Models and their conditions: loss-free start, only steam under the lid, potatoes already hot, equal air temperature in tank and lungs, total pressure and not gauge pressure. Tasks and solutions use the same assumptions.
- Mechanisms: bubble pressure in boiling, flash vaporisation with energy from the water's own cooling, losses growing with the temperature difference.
- Directions of all assumptions in s1 e and s3 d are right.
- s2 d now asks for the danger or the assumption that its last criterion marks.
- Safety sentences follow the guardrails (never hold the breath; open only after the pressure has dropped).
- Points add up (15 + 15 + 15); answers and points are identical in the three languages (compared by script). Other correct methods are accepted.
- Scope is FY3; s1 data are declared as calculated from a model.
- Figure: tangent, chord and points judged from figures.py; no rendered page was opened.
- Hash the same at the end.
