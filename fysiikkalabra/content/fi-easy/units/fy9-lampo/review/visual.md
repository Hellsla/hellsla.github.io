VERDICT: PASS
CONTENT-HASH: 0f1889a5b287c20b

This is a delta review of the new tasks s9 and s10 only (fi-easy).

## Blocking
- none

## Polish
- [Minor] s9 d answer and s10 situation ($1{,}0\,\text{l}$, $0{,}1\,\text{l}$; en $0.1\,\text{l}$) — in KaTeX's serif the unit "l" is nearly identical to the digit 1, so "0,1 l" reads as "0,11" at 390 px. The project writes litres as \text{l}, so this is a convention matter: if the convention is ever revisited use \ell or dm^3; no change asked here.
- [Minor] s10 b/c Muunnokset (Conversions) — the first row $T = 20 + 273{,}15$ has no unit/°C before the result row $= 293{,}15\,\text{K}$; add $\,{}^\circ\text{C}$ or write $T = (20 + 273{,}15)\,\text{K}$.
- [Minor] s9 task text — "10 °C 1,227 kPa" put two quantities side by side without a separator; the sentence reads smoother with "on 1,227 kPa" after a comma (equivalent in en/fi-easy).
- [Minor] Rubric step chips list "Kuvaaja / Graph" although the tasks have no graph; page-wide behaviour, not specific to the new tasks.

## Checked
- Playwright chromium at 360, 390, 768, 1280 px, all three languages (this report: fi-easy): s9 and s10 opened with all hints, model answers (seven-step blocks) and rubrics; full-height captures of both tasks taken (deviceScaleFactor 1), read in slices at 390 and 360 px (fi s9 390, fi s10 360, en s9/s10 360, fi-easy s9 360 and others); no horizontal overflow (document width equals viewport), no stray dollar signs or markup.
- Aligned substitution rows, display formulas inserted between paragraphs in s9 d Järkevyys, fractions and sub/superscripts render without clipping at 360 px; decimal comma (fi, fi-easy) and point (en), thin-spaced upright SI units and ${}^\circ\text{C}$ consistent; terminology consistent across the three languages; Common mistakes and Also accepted lists clean.
