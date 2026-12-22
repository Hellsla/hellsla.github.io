VERDICT: PASS
CONTENT-HASH: 8fe02a904d7f4acf

## Blocking
(none)

## Polish
- [Minor] solutions.md, "Amount of aluminium" (1280-1, 390-1, 360-1) — the second formula starts with `\cdot`, which KaTeX then sets as a unary sign: "10⁴ m ·150", with a word space before the dot and none after it; visible on desktop too — begin the second formula with `{}\cdot 150 \cdot …` so the dot gets operator spacing (same in the fi and fi-easy files if split alike).

## Checked
- Delta only: the three split formulas in solutions.md against origin/main; the rest of the page was not re-inspected.
- Given captures en-360-0, en-390-0, en-360-2, en-390-2; own captures 360-1, 390-1, 1280-0, 1280-1, 1280-2.
- Ratio and short-circuit formulas wrap cleanly before "≈" at 360/390 px and read as one line at 1280 px; no horizontal overflow at 360, 390 or 1280 px.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
