VERDICT: PASS
CONTENT-HASH: 084b999868939624

## Blocking
None.

## Polish
1. s2 d, solutions.md and the answer in tasks.json: 4190 · 17 : (2.26 · 10^6) = 0.0315, which rounds to 0.032, not 0.031. The answer given (about 3 %) and the tolerance are unaffected.
2. s2 d, last criterion: the statement does not ask for a danger or an assumption. A full account of what happens (steam and boiling water burst out) comes close to it, but adding "What danger is there?" would make the point fair.
3. solutions.md, s3 c: broken bracket, "(part d) estimates the effect of warming)".
4. solutions.md, s3 d: the conclusion has run into the temperature bullet. The model answer also gives no overall judgement of shorter or longer, only one per assumption.
5. s2 table: 232.3 kPa at 125 °C; steam tables give about 232.2. The row is not used.

## Checked
- Full review: read all of tasks.json (every rubric and detail), solutions.md, figures.json, answers.py and figures.py. No diff was used. Of the Finnish original, only the s2 d criterion and value were looked at.
- Recomputed with my own script from the task data:
  - s1: 237 W (chords 229 and 223 W, inside the accepted range), 0.594, loss 118.7 W, balance about 61 K above the air. The table follows the declared model within 0.14 K.
  - s2: 117.0 °C, 0.127 kg (0.130 with r at 117 °C), 3.15 %, 43 g, 2.4 mol, about 70 l.
  - s3: 248.15 kPa, 10.3 cm³, 14.7 l, 725 l, 36.3 min, 89 min at the surface, warming +11 %.
- Directions of every assumption in s1 e and s3 d are right.
- Boiling, flash vaporisation and heat-loss mechanisms are right. Breathing and lid safety follow the guardrails.
- Points add up (15 + 15 + 15); scope is FY3; the s1 data are declared as calculated.
- Figure: drew the model graph; tangent, chord and points agree with the data. Labels were read as source, not typeset; the built page was not opened.
- Hash the same at the start and the end.
