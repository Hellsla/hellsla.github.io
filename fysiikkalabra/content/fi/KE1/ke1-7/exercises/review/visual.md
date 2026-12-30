VERDICT: FAIL
CONTENT-HASH: 99d59bc0b50a397f

## Blocking
- [Major] solutions.md ke1-7-L2-05 (7-13), Järkevyys, 390 and 1280 px — the molar mass renders as a display box in mid-sentence and the obligatory comma before "joten" is missing; "joten 12,5 g on noin 0,05 mol sitä. Viisinkertaisena se on ..." reads clumsily — new student-facing text with a language error — use: "Kidevedellisen kupari(II)sulfaatin moolimassa on noin $250\,\text{g/mol}$, joten näytteessä sitä on noin $0{,}05\,\text{mol}$. Vettä on viisinkertainen määrä eli noin $0{,}25\,\text{mol}$." (no "=", so it stays in the text).

## Polish
- [Minor] solutions.md 7-4 (ke1-7-L1-04), Substitution, first block, 1280 px (open-exercises-1280-2) — still shows: the continuation rows "= ..." start left of the first row's equals sign (aligned in the second block; phone wraps fine) — align in the shared math layout.

## Checked
- Delta. Opened open-exercises-1280-2 and open-exercises-L2-1280-3 (fi capture, layout shared).
- Own element captures from preview (scratchpad) of 7-4 (L1-04), 7-13 (L2-05), 7-20 (L3-05): 390 px cards, every solution open; 7-4 and the end of 7-13 also at 1280 px.
- L1-04 Kaava with n = m/M and Valmiste A/B labels in L3-05 render clearly, nothing clipped.
- check_layout.py ke1-7 --width 390 rerun: OK in all three languages (the packet shows an older FAIL).

## Scores
illustrations 4 · typography 4 · Finnish 3 · accessibility 4
