VERDICT: PASS
CONTENT-HASH: f32e2283409f1d1b
SCOPE: delta added-exercise from 1ace0703ffbec0e1 base 86e9f24666d2
## Blocking

## Polish
- content/en/FY4/fy4-6/exercises/exercises.json (fy4-6-L1-10, correct choice feedback) — "hundreds of newtons" next to the keyed answer $10^{3}\,\text{N}$ can read as a contradiction to a student; add "which rounds to the order $10^{3}\,\text{N}$ because $4.9 > \sqrt{10} \approx 3$" or similar, as the solution does.
- content/en/FY4/fy4-6/exercises/solutions.md (fy4-6-L1-10, Closer calculation) — the threshold "above 3" is the usual shorthand for $\sqrt{10} \approx 3.16$; saying so once would make the rule exact (no number lies between 3 and 3.16 here, so no answer changes).

## Checked
- Delta scope: only fy4-6-L1-10 added; hash f32e2283409f1d1b at the start and the end (`--lang en`).
- Physics: sliding starts when the push exceeds the maximum static friction $\mu_0 N$; horizontal floor and horizontal push, so $N = mg$; the solution states that condition in its assumptions; terms follow the friction guardrail (static friction, coefficient of static friction).
- Recomputed with my own script (threshold $\sqrt{10}$): $F = 0.5 \cdot 100 \cdot 9.81 = 490.5\,\text{N}$, order $10^{3}$; with $\mu_0 = 0.4\ldots0.6$: 392…589 N, order $10^{3}$ throughout, so the key holds across the stated range; answers.py asserts the same.
- Distractors each really wrong and their feedback right: steel on ice $0.014 \cdot 981 = 13.7\,\text{N}$ → $10^{1}$ (and $0.5/0.014 = 36$, "more than thirty times"); $g$ left out, 50 → $10^{2}$; $g$ twice, $4.81\cdot10^{3}\,\text{N}$ → $10^{4}$, equal to the weight of 490 kg. Exactly one choice is correct.
- Reasonableness: 490 N equals the weight of about 50 kg; the value fits experience.
- Solution complete: asked, principle, assumptions, symbolic formula before numbers, mental estimate, closer calculation, answer, range check.
- Steel–ice value 0.014 is the same as in fy4-6-L1-09 (MAFY).
- answers.py run: every printed answer unchanged; L1-10 is a choice item with no printed key, checked by its asserts.
