VERDICT: FAIL
CONTENT-HASH: 3bb76ec56defdd8d

## Blocking
- [Major] inquiry.json `closest-approach` solution, Substitution (capture stage-sovella-390-4, also visible in contact-2 #20) — At 390 px the `kq_1q_2 = 8.988 · 10^9 N·m²/C² · 1.602 · 10^-19 C · 1…` formula is still clipped at the right edge of its box. The last factor (`1.266 · 10^-17 C`) is cut off. The `d = …` row now fits at 390 px, and both rows fit at 1280 px. — The substitution is the student's check of the computation, and a clipped formula is the defect Round 1 reported. It is only partly fixed. — Break this one product into two inline formulas. Either give the product of the charges first, `$q_1q_2 = 1.602 \cdot 10^{-19}\,\text{C} \cdot 1.266 \cdot 10^{-17}\,\text{C}$`, then `$kq_1q_2 = 8.988 \cdot 10^{9}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{C}^2} \cdot …$`. Or use `\text{N}\cdot\text{m}^2/\text{C}^2` so that the chain wraps. Then re-run `check_layout.py --width 360` with the solutions open.

## Polish
- None found in the captures I opened.

## Checked
- Hash at the start and end: 3bb76ec56defdd8d. The captures are current for that hash.
- Opened: stage-sovella-390-4 and stage-sovella-1280-3 (the closest-approach solution), contact-1 (top, opening, Pohdinta, Ennusta, Tutki) and contact-2 (Teoria, Esimerkit, Testaa ja arvioi, people).
- The Round 1 fix is in place. Given, Principle, Formula, Unit conversions, the d row, Answer and Reasonableness are now readable at 390 px and 1280 px. The remaining clip is the one named above.
- Not opened one by one: the individual figure captures, contact-3 to 5, the teacher notes and the credits. The figures are judged only from the contact sheets, where they looked consistent and legible.

## Scores
illustrations 4 · typography 3 · Finnish 4 · accessibility 4
