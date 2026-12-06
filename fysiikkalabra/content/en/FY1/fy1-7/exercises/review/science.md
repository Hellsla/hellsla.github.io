VERDICT: PASS
CONTENT-HASH: 1f0fb02a51a67f4f

## Blocking

## Polish
- solutions.md:441 — since $\rho$ is given, the only free assumption is $h$. The range could therefore be $h = 2.5\ldots3.5\,\text{m}$ alone, giving $194\ldots271\,\text{kg}$. The stated $180\ldots270\,\text{kg}$ is still correct and has the same power of ten. — Optional: drop $\rho = 1.2$ from the range.
- exercises.json:143 and :151 — options $10^{1}$ and $10^{3}$ now both come from a height off by a factor of ten (one too small, one too large). Both errors are real and computed correctly, but neither option checks a density slip. That is acceptable, because the density is given. — No change needed.

## Checked
- Round 3 fix 1: the density sentence ($1.29\,\text{kg/m}^3$) now comes before the question at exercises.json:132. The question is the last sentence.
- Round 3 fix 2: the $10^{1}$ feedback names a real slip ($h = 0.3\,\text{m}$). Recomputed: $V = 18\,\text{m}^3$, $m = 1.29\cdot18 = 23.2\,\text{kg} = 2.3\cdot10^{1}\,\text{kg}$, so the option is $10^{1}$. The number and the reasoning are right.
- Round 3 fix 3: solutions.md:430 now says the density is "given". This matches the task text. The remark that the value at $15\,{}^\circ\text{C}$ is $1.226\,\text{kg/m}^3$ is right and does not change the answer.
- Recomputed reference: $m = \rho A h = 1.29\cdot60\cdot3 = 232\,\text{kg}$. The mantissa is 2.3, so the answer is $10^{2}$, and exactly one option is correct. R1 holds (2.3 is not in $2.5\ldots3.5$).
- R2: the extremes $1.2\cdot60\cdot2.5 = 180\,\text{kg}$ and $1.29\cdot60\cdot3.5 = 271\,\text{kg}$ are both $10^{2}$. answers.py asserts this and runs without error.
- Option $10^{3}$: $h = 30\,\text{m}$ gives $2.3\cdot10^{3}\,\text{kg}$. Option $10^{5}$: a room full of water gives $1000\cdot180 = 1.8\cdot10^{5}\,\text{kg}$. Each feedback names its error and computes the right consequence.
- The height range $2.5\ldots3.5\,\text{m}$ is defensible for a classroom.
- The options are short powers of ten and fit 360 px. A level-1 task needs no `reasons`.
- Hash with `--exercises --lang en` at the start and the end: 1f0fb02a51a67f4f.
