VERDICT: PASS
CONTENT-HASH: 85c8c2ba783c3023
SCOPE: delta added-exercise from 228beb400ac948b4 base 7c23a78e2fbb
## Blocking

## Polish
- content/en/FY4/fy4-9/exercises/solutions.md (fy4-9-L2-10, Reasonableness) — "the force is only $620\,\text{N}$" with bent knees is the net force. The floor's force would be about $620 + 690 \approx 1.3\cdot10^{3}\,\text{N}$. The task defines F as the net force, so this is correct, but "the net force is only …" would stop a reader taking 620 N as the floor's push (C; optional).

## Checked
- Hash 85c8c2ba783c3023 at the start and the end; only fy4-9-L2-10 judged (delta: added exercise).
- Model: $v = \sqrt{2gh}$ (free fall, air resistance ignored as the task says), $\Delta p = mv$ to 0, average net force $F = \Delta p/\Delta t$. That is the impulse principle from the glossary, and the task asks for the net force.
- My recomputation: $v = 4.429\,\text{m/s}$, $p = 310.1\,\text{kg·m/s}$, $F = 6.20\cdot10^{3}\,\text{N}$, $a = 88.6\,\text{m/s}^2$, $F/mg = 9.03$. These match the feedback and the solution ("about nine times the weight").
- Order of magnitude: the mantissa 6.2 is ≥ 3, so $10^{4}\,\text{N}$; the range $h = 0.8…1.2\,\text{m}$, $\Delta t = 0.04…0.06\,\text{s}$ gives $4.62\cdot10^{3}…8.49\cdot10^{3}\,\text{N}$, the same decade. The head estimate gives $6.3\cdot10^{3}$.
- Distractors: $\Delta t = 5\,\text{s}$ gives 62 N ($10^{2}$), 0.5 s gives 620 N ($10^{3}$) and 5 ms gives $6.2\cdot10^{4}$ ($10^{5}$). Each is really wrong and its feedback is right; exactly one choice is correct.
- Reasons: only the first is correct. The "$mv$ is a force" feedback (wrong unit) and the "gravity stops you" feedback ($ma = 6.2\cdot10^{3}\,\text{N}$) are right. The time-independence feedback (0.5 s vs 0.05 s) is right and the safety point (bend your knees) holds.
- answers.py asserts pass; its numbers match the translation (same numbers and powers of ten as the Finnish set).
- Solution complete: asked, principle, assumptions, symbols first, estimate, closer calculation, answer, reasonableness; $g = 9.81\,\text{m/s}^2$.
