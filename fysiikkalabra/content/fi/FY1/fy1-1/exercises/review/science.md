VERDICT: PASS
CONTENT-HASH: c060a083accc6da4

## Blocking
- none

## Polish
- none

## Checked
- The only change is solutions.md:182 in L2-07. The old text said "half of the smallest scale division, here about 0,25 mm". With the ruler's 1 mm division that half would be 0,5 mm, so the sentence contradicted itself. The new text takes half of the 0,5 mm reading resolution and gets 0,25 mm. That matches the task text in exercises.json ("puolen millimetrin tarkkuudella"), the Annettu line (solutions.md:172) and the comment in answers.py.
- Guardrail on reading a scale: the sentence keeps the guardrail's frame ("yksinkertaisessa tilanteessa", "esimerkiksi"). The next paragraph still says that other error sources make the total uncertainty larger. Half the 0,5 mm reading step is a fair level-C version of the "half the smallest division" rule.
- I recomputed: 0,5 mm / 2 = 0,25 mm; 0,25 mm / 300 = 8,3·10⁻⁴ mm ≈ 0,001 mm per sheet (right). The least-squares line through the origin gives 0,1019 mm per sheet, so h(300) ≈ 30,56 mm ≈ 30,6 mm, and 30,6 mm / 300 = 0,102 mm. This agrees with answers.py and with the solution. The answer and the tolerance did not change.
- The hash was c060a083accc6da4 at the start and at the end.
