VERDICT: PASS
CONTENT-HASH: 272905bb6f97da37
SCOPE: delta added-exercise from 525d746e2d9a472a base 7c23a78e2fbb

## Blocking

## Polish
- content/fi/FY4/fy4-6/exercises/solutions.md:410 (L1-10 Periaate) — "suurimman lepokitkan $F_{\max} = \mu_0 N$". Use the guardrail term and the lesson's symbol, "täysin kehittyneen lepokitkan eli lähtökitkan $F_{\mu 0} = \mu_0 N$", as L1-07 does (same note as the earlier L2-04 polish). The correct-choice feedback says "suurin lepokitka" too.
- exercises.json:151 (L1-10, option $10^{1}\,\text{N}$ feedback) — it compares a static case with MAFY's steel–ice *liukukitka*kerroin $0{,}014$. The numbers are right ($14\,\text{N}$), but the feedback could say outright that this is a sliding coefficient for steel runners on ice, unlike the fridge's static case.

## Checked
- Only L1-10 was added (exercises.json, solutions.md, answers.py lines).
- Recomputed: $F = \mu_0 m g = 0{,}5 \cdot 100 \cdot 9{,}81 = 490\,\text{N}$, mantissa $4{,}9$ → $10^{3}\,\text{N}$. R1 holds. R2 holds: $\mu_0 = 0{,}4\ldots0{,}6$ gives $392\ldots589\,\text{N}$, all $10^{3}$.
- Wrong options: $13{,}7\,\text{N}$ → $10^{1}$; $50$ ($g$ left out) → $10^{2}$; $4{,}81\cdot10^{3}\,\text{N}$ ($g$ twice) → $10^{4}$. All match their options. "$\approx 490\,\text{kg}$:n paino" is right.
- Physics: on a horizontal floor $N = mg$, and sliding starts when the push exceeds $\mu_0 N$. The task says lepokitkakerroin and "vähintään". Static friction is not presented as always $\mu_0 N$.
- Exactly one choice is correct. The solution has its assumptions, the symbolic formula, the estimate, the exact calculation and a range check. Level 1 without reasons follows the type 5 rules.
- No "liikekitka" and no "lämmöksi".
- Hash 272905bb6f97da37 at start and end.
