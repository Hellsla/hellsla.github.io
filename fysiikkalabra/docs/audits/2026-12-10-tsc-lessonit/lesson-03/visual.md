VERDICT: PASS

## Blocking
(none) Both round-1 Major findings are fixed: stacked-row labels at 390 px are plain text (orbit-types, sol-table), and Figure 3 is redrawn (label clear of the arrow, reflection point inside the swath).

## Polish
- [Minor] Tables (orbit-types, readings, sol-table) at 390 px and 1280 px: the first column (height, e.g. "400 km") is set in a smaller face than the other cells. Same size as the others would help.
- [Minor] Worked example heading at 390 px: "Worked example: an orbit at the height of 400 km" breaks before "400 km". Join with a non-breaking space.
- [Minor] sol-table: the pattern paragraph still has inline fractions of numbers, (5.55 * 10^3)^2/(6.771 * 10^6)^3. They are readable; a display row would be tidier.
- [Minor] sol-ex7 at 390 px: the substitution row with the exponent 1/3 is wide, but it is not clipped.

## What works
- Checked captures: orbit-types, fig-3, sol-table, sol-ex7, sol-image, ex-iss, exit at 390 px; top, sol-table, exit at 1280 px. Figure 1 is smaller now and sits better beside the objectives.
- Derivation of T^2/r^3 is a display block; the orbit-law inline fraction is gone.
- Solutions follow principle, symbols, substitution, answer, check, one equation per row with aligned equals signs; units are LaTeX everywhere I looked.
- Exit ticket and exercise cards are clean at both widths; no overflow or clipping seen.
- The sticky "3/6 Investigate" bar overlaps content only in the full-page captures (a screenshot artefact).
