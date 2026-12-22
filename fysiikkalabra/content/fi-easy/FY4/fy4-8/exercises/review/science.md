VERDICT: PASS
CONTENT-HASH: 60287261852432c8
SCOPE: delta added-exercise from 3b35764bb6843951 base 59cea5741c08
## Blocking

## Polish
- content/fi-easy/FY4/fy4-8/exercises/exercises.json (fy4-8-L1-10, correct-choice feedback) — "energiaperiaatteen mukaan $mgh = \tfrac12 mv^2$" while the solution says "mekaaninen energia säilyy" (the lesson's mekaanisen energian säilymislaki, the case $W = 0$) — "mekaanisen energian säilymislain mukaan".

## Checked
- Hash 60287261852432c8 at the start and the end. Only fy4-8-L1-10 is judged (delta).
- Physics: a free fall from rest with air resistance ignored, so mechanical energy is conserved, $v = \sqrt{2gh}$. This is the lesson's formula and in FY4 scope.
- Recomputed: $v = \sqrt{2 \cdot 9{,}81 \cdot 5{,}0} = 9{,}90\,\text{m/s}$, so the order of magnitude is $10^1$. For $h = 4{,}5\ldots5{,}5\,\text{m}$, $v = 9{,}40\ldots10{,}39\,\text{m/s}$, the same order of magnitude. $10\,\text{m/s} = 36\,\text{km/h}$.
- Exactly one option is correct. Distractors: $\sqrt{h} = 2{,}24$ gives $10^0$, and $v^2 : 2g = 0{,}255\,\text{m}$; $gh = 49$ gives $10^2$ ($\approx 177\,\text{km/h}$); $g \cdot 500 = 4905$ gives $10^4$. Each feedback names the real error.
- The task defines the order of magnitude ("lähin kymmenpotenssi"), and that agrees with the factor-above-3 rule in the feedback and in answers.py `decade`.
- answers.py asserts run clean. The task is multiple choice, so it has no numeric key.
- Solution complete: asked, principle, assumptions, symbolic formula, mental estimate, closer calculation with units, answer and a range check.
- Translation matches fi: the same numbers, powers of ten and wrong-option reasoning.
- Captures opened: none.
