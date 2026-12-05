VERDICT: PASS
CONTENT-HASH: b8a81b789b7f5e21

## Blocking
(none)

## Polish
- [Minor] s9 solution, percentage chain (narrow variant) — the first row has no `=`, so the following rows are pushed far right and leave a wide empty left margin — start the chain with `\dfrac{R_\text{A}}{R_\text{s}} \cdot 100\,\%` and `&=` on the second row only if mathlayout allows; optional.

## Checked
- Round 5 delta only, rendered at 360 px from preview/en/fy9-kokeellisuus.html: crate weight chain (G = mg = 20 kg · 9.81 m/s² = 196 N): one inline line, 328 px box, no clipping, page scrollWidth 360 (no horizontal overflow).
- s9 percentage chain (mj-narrow variant, rendered with the page's KaTeX in a 328 px box): 0.50 Ω / 1.8 Ω · 100 % = 27.8 % ≈ 28 % fits, fractions and units upright, no overflow.
- Diff e5c7bf1764 touches only the crate chain in unit.md; nothing else in the page changed.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
