VERDICT: PASS
CONTENT-HASH: 169f3276347faca7

## Blocking
None. The previous item (fy3-k6 e) is fixed: the impossible temperature-symmetry suggestion is gone from the conclusion criterion and the model answer, replaced by better insulation of the container. A thicker or better-insulated polystyrene container, like a lid or drying the ice, is a workable improvement that reduces the heat leak from the room.

## Polish
- tasks.json and solutions.md fy3-k7 e: "even in the worst case" overclaims. At a 35 % plant the pump emits about 324 kg, more than the oil boiler's 296 kg; say "with these figures".
- tasks.json fy3-k5 c: rho g h and p1 - rho g h both round to 325 kPa, so the answer box accepts a student who stops at the hydrostatic pressure; h = 30,0 m would avoid it.
- tasks.json fy3-k6 d: tolerance 0.09 accepts the data-book 333 kJ/kg printed in part e; 0.05 would not.
- solutions.md fy3-k6 e: the conclusion and improvements sit inside the third error-source bullet; give them their own paragraph.
- tasks.json fy3-k3: "the total mass of the piston and the mass" and "a lightly moving piston": use "a weight" and "a light, freely moving piston".

## Checked
- Read in full in this language: every text field of tasks.json (through a flattened dump: intro, sections, ten choice items, k2-k7 with rubrics) and all of solutions.md (with SVG drawing code reduced to the descriptions and labels).
- git diff against HEAD for tasks.json and solutions.md: only the k6 e improvement wording changed.
- Osa 1 distractors are real errors; Osa 2 and Osa 3 rise in demand, give the needed data and end in interpretation or evaluation; workload fits 120 minutes.
- Not read: answers.py and figures.py source (packet shows answers.py output only). No captures or rendered page opened.
