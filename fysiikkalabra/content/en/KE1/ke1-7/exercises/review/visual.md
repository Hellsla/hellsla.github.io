VERDICT: FAIL
CONTENT-HASH: d8e12a3d3f83f74f

## Blocking
- [Major] solutions.md ke1-7-L2-05 (7-13), Sense check, 390 and 1280 px — the molar mass renders as a display box in mid-sentence and the comma before "so" is missing — a broken sentence in new text — use: "The molar mass of hydrated copper(II) sulfate is about $250\,\text{g/mol}$, so $12.5\,\text{g}$ of it is about $0.05\,\text{mol}$. Five times that is about $0.25\,\text{mol}$ of water." (no "=", so it stays in the text).

## Polish
- [Minor] solutions.md 7-4 (ke1-7-L1-04), Substitution, first block, 1280 px (open-exercises-1280-2) — still shows: the continuation rows "= ..." start left of the first row's equals sign (aligned in the second block; phone wraps fine) — align in the shared math layout.
- [Minor] exercises.json, the g/mol option's feedback (judged from the diff) — "the Avogadro constant" twice in a row — "This is the numerical value of the Avogadro constant, which gives the number of particles per mole, not a mass."

## Checked
- Delta. 7-4 alignment checked on this language at 1280 px.
- Own element captures from preview (scratchpad) of 7-4 (L1-04), 7-13 (L2-05), 7-20 (L3-05): 390 px cards, every solution open; 7-4 and the end of 7-13 also at 1280 px.
- L1-04 Kaava with n = m/M and Product A/B labels in L3-05 render clearly, nothing clipped. Avogadro wording changes read in the diff only.
- check_layout.py ke1-7 --width 390 rerun: OK in all three languages (the packet shows an older FAIL).

## Scores
illustrations 4 · typography 4 · Finnish 3 · accessibility 4
