VERDICT: PASS
CONTENT-HASH: 733ba744d453edc0

This is a delta review of the new tasks s9 and s10 only (redone after the content changed).

## Blocking
- none

## Polish
- [Minor] s9 d answer and s10 situation ($1{,}0\,\text{l}$, $0{,}1\,\text{l}$; en point) — the unit "l" looks almost like the digit 1 in KaTeX serif ("0,1 l" reads "0,11"). Project convention, no change asked; use \ell or dm^3 only if the convention is revisited.
- [Minor] s10 b/c Muunnokset — first row $T = 20 + 273{,}15$ has no °C before the result row; add $\,{}^\circ\text{C}$.
- [Minor] Rubric step chips list "Kuvaaja / Graph" although the tasks have no graph (page-wide behaviour).

## Checked
- Playwright chromium at 360, 390, 768, 1280 px (fi-easy, new hash): s9 and s10 opened with all hints, model answers and rubrics; full-height captures read in slices (fi-easy s9/s10 at 360, en s10 at 390, fi s10 at 390 and earlier fi/en captures); no horizontal overflow, no stray markup or dollar signs.
- Rewritten short-sentence s10 text and solutions render cleanly; s10 b/c now have no answer field (hints and model answers only, no empty input); s9 d assumptions sentence fits; aligned substitution rows, display formulas in Järkevyys, decimal comma/point, thin-spaced SI units and ${}^\circ\text{C}$ consistent; terminology consistent across languages; Common mistakes lists clean.
