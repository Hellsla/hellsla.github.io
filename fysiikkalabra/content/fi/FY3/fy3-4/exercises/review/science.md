VERDICT: PASS
CONTENT-HASH: dc838db515bf75da
SCOPE: delta added-exercise from 193be784ebdb32a8 base 7c23a78e2fbb

## Blocking

## Polish
- solutions.md:257 (fy3-4-L2-09) — the row substitutes $1{,}01\cdot10^{5}\,\text{Pa}$ but writes $F = 1013\,\text{N}$, which needs $101\,325\,\text{Pa}$; with the shown value it is $1010\,\text{N}$ — write $1{,}013\cdot10^{5}\,\text{Pa}$ or $F \approx 1010\,\text{N}$. The order of magnitude does not change.

## Checked
- fy3-4-L2-09: the right law ($p = F/A$, so $F = pA$). A horizontal palm with pressure perpendicular to the surface fits the slot's scalar-force note. Inside FY3 "lämpötila, paine".
- Recomputed: $101\,325\,\text{Pa}\cdot0{,}010\,\text{m}^2 = 1013\,\text{N}$, so $10^{3}\,\text{N}$. The extremes $665\ldots1365\,\text{N}$ stay in the same decade, as the Järkevyys says.
- Distractors recomputed, each really wrong and its feedback right: $10^{-4}\,\text{m}^2$ gives $10\,\text{N}$, $1\,\text{m}^2$ gives $1{,}01\cdot10^{5}\,\text{N}$, $p/A$ gives $1{,}0\cdot10^{7}$ in Pa/m². Exactly one option and one reason are correct.
- cm² → m² conversion right. The solution derives symbolically ($F = pA$) before substituting.
- The cause stated in the Järkevyys is right: the air presses on the underside of the palm too, so the forces cancel.
- MAFY's standard pressure is used. The "≈100 kg mass" comparison is right ($1013\,\text{N}/9{,}81\,\text{m/s}^2 \approx 103\,\text{kg}$).
- answers.py: the asserts match my own decade function, with 3 as the boundary.
- The hash was the same at the start and the end.
