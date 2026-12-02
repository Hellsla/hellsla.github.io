VERDICT: PASS
CONTENT-HASH: 3aaa6f980bce829b

## Blocking

## Polish
- content/fi/FY6/fy6-10/lesson.md:182 — "kummankin varauksen kaksinkertaistaminen nelinkertaistaa" is right (both doubled: $2\cdot2 = 4$), and en ("doubling both charges quadruples") and fi-easy say the same. Some readers take "kummankin" as "either one", which would make it wrong. — "molempien varausten kaksinkertaistaminen" removes the doubt.
- content/fi/FY6/fy6-10/inquiry.json (koe-2 conclusion `model`) — the intro and the prompt ask about like and unlike charges, but the model answer describes only the unlike case ("päättyivät negatiiviseen"). — A short clause would cover the like case: with like charges the lines turn away from each other and do not meet. The criterion asks only for the direction, so this is not a gap in the assessment.

## Checked
- Delta: the koe-2 intro sentence that turns on *Kenttäviivat*, the extended prompt, the model-answer sentence and the fifth criterion; the Yleinen virhekäsitys wording. The teacher-approved pictures were not judged.
- The sim has the *Kenttäviivat* select (piilossa/näkyvissä). It is not an adapter parameter, so koe-2's locks on q1 and r leave it usable. `reset` hides it, and the student turns it on after the measurements as the intro says.
- `fieldLines` in sim.js: Coulomb superposition $\overline{E} \propto \sum q\,\hat r/r^2$. Lines are traced along $+\overline{E}$ from a positive charge and along $-\overline{E}$ from a negative one. The arrowhead is multiplied back by `dir`, so it always points along $\overline{E}$: out of +, into −. The number of lines is proportional to |q|, and lines are not drawn twice for opposite charges.
- With like signs the lines leave (+,+) or enter (−,−) both spheres and turn away from each other. With unlike signs they run from + to −. This matches lesson.md:72–74 and 234 and the glossary's "pistevaraus".
- The new criterion ("positiivisesta ulospäin ja negatiiviseen sisäänpäin") asks only what the prompt asks, and the theory gives it.
- Qualitative point-charge field: inside the slot's täsmennys. No new numbers; the model answer's values are unchanged (3,99, 0,999, 0,250 and 2,00 mN, checked in the previous round).
- The Yleinen virhekäsitys reads the same in fi, en and fi-easy. Equal and opposite forces (third law) are unchanged.
- The hash was the same at the start and the end.
