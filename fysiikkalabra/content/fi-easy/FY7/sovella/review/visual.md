VERDICT: PASS
CONTENT-HASH: 6a25badf2e4e8caf

## Blocking
(none)

## Polish
- [Minor] solutions.md line 193 (Alumiinin määrä) — the second formula starts with `\cdot`, so KaTeX treats it as a leading sign: "·150" has no space after the dot, visible at 360/390 px and in mid-line at 1280 px ("m ·150"). — Write `${}\cdot 150 \cdot 10^{-6}\,\text{m}^2 \approx 20\,\text{t}$`.

## Checked
- Delta: the three split formulas (diff against origin/main); nothing else judged.
- fi-easy-360-0, -390-0 (isotope ratio), fi-easy-360-2, -390-2 (short-circuit force): wrap before ≈, readable.
- Own captures of the built page: Alumiinin määrä at 360, 390, 1280 px (wraps before the dot); the other two splits at 1280 px, one line, reading naturally.
- Page horizontal overflow 0 px at 360, 390, 1280.

## Scores
illustrations 5 · typography 4 · Finnish 4 · accessibility 4
