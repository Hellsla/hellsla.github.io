VERDICT: FAIL
CONTENT-HASH: 9f503662ae8c082d

## Blocking
- exercises.json:306 (fy7-14-L2-09, option $10^{-5}\,\text{m}$; answers.py L2-09 distractor assert), kind B: the diagnosed error $\lambda \cdot 4n$ gives $3{,}04\cdot10^{-6}\,\text{m}$. Its mantissa 3,04 lies inside the 2,5…3,5 band that R1 treats as ambiguous, and between 3 and $\sqrt{10}$. With the cut at 3 it is $10^{-5}$; with the usual logarithmic rounding ($\log_{10} = -5{,}52$) it is $10^{-6}$. A student who makes exactly this error and picks $10^{-6}$ is told he took the whole wavelength as the thickness, which is a wrong diagnosis. Fix: replace this option's error with one whose result sits clearly in a decade, and add the R1 mantissa check for every distractor to answers.py. An alternative is $\lambda : (2n) = 1{,}99\cdot10^{-7}$, but that shares a decade with the key, so a different error is needed. Or, as a minimum, say in both the $10^{-5}$ and the $10^{-6}$ feedback that $3{,}04\cdot10^{-6}$ rounds up because its mantissa is over 3.

## Polish
- solutions.md:244 (L3-05): the row $2d = k\lambda$ silently uses $n = 1{,}00$ of air (carried).
- exercises.json fy7-14-L2-09, reason "$d = \lambda : 4$": $137{,}5\,\text{nm}$ is in the same decade as the key, not "lähes sama". Write "sama suuruusluokka, mutta perustelu on väärä".

## Checked
- Added fy7-14-L2-09: both reflections invert ($1{,}00 < 1{,}38 < 1{,}52$, glass named in the task), so the destructive condition with $k = 0$ is $2nd = \lambda/2$ and $d = \lambda/(4n)$. This matches the lesson and its $99{,}6\,\text{nm}$.
- Recomputed: $d = 9{,}96\cdot10^{-8}\,\text{m}$, giving $10^{-7}\,\text{m}$ (both conventions). R2: $500\ldots600\,\text{nm}$ gives $9{,}06\cdot10^{-8}\ldots1{,}09\cdot10^{-7}\,\text{m}$, the same decade. R1 holds for the key.
- Other distractors: nm read as µm gives $9{,}96\cdot10^{-5}$, so $10^{-4}$. $d = \lambda$ gives $5{,}5\cdot10^{-7}$, so $10^{-6}$. Both are unambiguous, and their feedback is right. Exactly one correct option and one correct reason.
- The reasonableness check (a thousandth of a hair) is right.
- answers.py asserts run and pass. The hash was the same at the start and the end.
