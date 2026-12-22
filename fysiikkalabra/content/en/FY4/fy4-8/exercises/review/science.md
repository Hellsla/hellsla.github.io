VERDICT: PASS
CONTENT-HASH: d38f91a107af15e6
SCOPE: delta added-exercise from 9cc204efa1efbd97 base 7c23a78e2fbb
## Blocking

## Polish
- content/en/FY4/fy4-8/exercises/exercises.json (fy4-8-L1-10, correct-choice feedback) — "by the energy principle $mgh = \tfrac12 mv^2$" while the solution names conservation of mechanical energy (the special case with no work by other forces) — "by conservation of mechanical energy".
- content/en/FY4/fy4-8/exercises/exercises.json (fy4-8-L1-10, text) — unlike the fi-easy text, the English text does not say what the order of magnitude is (the nearest power of ten), and the "factor above 3" rule in the feedback depends on that. Optional: add "The order of magnitude is the nearest power of ten."

## Checked
- Hash d38f91a107af15e6 at the start and the end. Only fy4-8-L1-10 is judged (delta).
- Physics: a free fall from rest with air resistance ignored, so mechanical energy is conserved, $mgh = \tfrac12 mv^2$, $v = \sqrt{2gh}$. It is in FY4 scope and in the brief's lesson.
- Recomputed: $v = \sqrt{2 \cdot 9.81 \cdot 5.0} = 9.90\,\text{m/s}$, so the order of magnitude is $10^1$. For $h = 4.5\ldots5.5\,\text{m}$, $v = 9.40\ldots10.39\,\text{m/s}$, the same order of magnitude. $10\,\text{m/s} = 36\,\text{km/h}$.
- Exactly one option is correct. Distractors: $\sqrt{h} = 2.24$ gives $10^0$, and falling from $2.24\,\text{m/s}$ takes $h = v^2/2g = 0.255\,\text{m}$; $gh = 49$ gives $10^2$ ($49\,\text{m/s} \approx 177 \approx 180\,\text{km/h}$); $g \cdot 500 = 4905$ gives $10^4$. Each feedback names the real error.
- answers.py asserts (decades of lo, ref, hi and the three wrong values) run clean. The task is multiple choice, so it has no numeric key.
- Solution complete: asked, principle, assumptions, symbolic formula, mental estimate, closer calculation with units, answer and a real range check.
- Translation matches fi: the same numbers, powers of ten and wrong-option reasoning.
- Captures opened: none.
