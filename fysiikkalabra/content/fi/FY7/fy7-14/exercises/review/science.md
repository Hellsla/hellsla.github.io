VERDICT: PASS
CONTENT-HASH: 2bbaaafd7c5191b8
SCOPE: delta added-exercise from 65d2b5c9fbb96d6a base 80871a5bf658

## Blocking

## Polish
- solutions.md:244 (L3-05) — the row $2d = k\lambda$ silently uses $n = 1{,}00$ of air — name it (carried, not part of this delta).

## Checked
- Round-1 Blocking fixed: the ambiguous $10^{-5}$ option (from $\lambda \cdot 4n = 3{,}04\cdot10^{-6}$) is replaced by $10^{2}\,\text{m}$. That option is the unit nm dropped: $550 : (4 \cdot 1{,}38) = 99{,}6$, read as metres. Its mantissa 9,96 gives $10^{2}$ under both the cut at 3 and the cut at $\sqrt{10}$. The feedback diagnoses the error correctly and gives the right conversion.
- Physics unchanged and right: both reflections invert ($1{,}00 < 1{,}38 < 1{,}52$), the destructive condition with $k = 0$ is $2nd = \lambda/2$, so $d = \lambda/(4n) = 9{,}96\cdot10^{-8}\,\text{m}$, giving $10^{-7}\,\text{m}$. This matches the lesson's $99{,}6\,\text{nm}$.
- R1: no mantissa of the key or of any distractor is in 2,5…3,5 (answers.py now asserts this for every distractor). R2: $500\ldots600\,\text{nm}$ gives $9{,}06\cdot10^{-8}\ldots1{,}09\cdot10^{-7}\,\text{m}$, the same decade.
- Other distractors: nm read as µm gives $9{,}96\cdot10^{-5}$, so $10^{-4}$. $d = \lambda$ gives $5{,}5\cdot10^{-7}$, so $10^{-6}$. Both are unambiguous, and their feedback is right. Exactly one option is correct.
- Reasons: exactly one is correct. The "$\lambda : 4 = 137{,}5\,\text{nm}$" feedback now says "sama suuruusluokka, mutta perustelu on väärä", which is right ($1{,}375\cdot10^{-7}$).
- The reasonableness checks are right: about $0{,}18$ of the wavelength, and about a thousandth of a hair.
- answers.py runs and its asserts pass. The hash was the same at the start and the end.
