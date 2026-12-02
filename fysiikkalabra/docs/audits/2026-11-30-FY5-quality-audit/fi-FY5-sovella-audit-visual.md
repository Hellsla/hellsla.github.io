VERDICT: PASS
CONTENT-HASH: e15d7cb149da0d0d

## Blocking
(none)

## Polish
- [Minor] Mallivastaus a)–b), captures page-1280-3 and page-1280-8 — "600 kNm", "600 000 Nm", "42 000 kg · m": moment units are written without a separator ("kNm", "Nm"), and the "1 t" example mixes grouping styles ("2000 kg", "2580 kg", "42 000 kg · m", "600 000 Nm") — write moments as `\text{kN}\cdot\text{m}` / `\text{N}\cdot\text{m}` and group thousands one way (thin space from 4 digits, or none consistently).
- [Minor] fig-5-390 (Urkupilli) — the signal axis has no tick labels or unit: the label "signaali" alone leaves amplitude unscaled. Fine as an arbitrary-unit trace, but add "(suht.)" or "(mielivaltainen yksikkö)" in LaTeX so the student knows it is not a calibrated scale.
- [Minor] fig-3-390 (Jupiterin kuut) — the "Io" and "Europa" labels sit beside the line, not by their points, so at 390 px it is a guess which point each names (Europa's label is below Io's point). Move each label next to its own point.
- [Minor] Solution texts, "2,0 t:n", "40 m:n" — a case suffix after a unit with a colon reads clumsily in KaTeX; rephrase ("kuorman massa 2,0 t", "puomin pituus 40 m").

## Checked
- Opened: fig-1…fig-5 at 390 px, top-390, top-1280, contact-1, page-1280-3 and page-1280-8. Did not open the other 390 px and 1280 px page parts or the stage captures; I judged those from the contact sheet and the source only.
- Fig 1 (crane) is legible: the labels are LaTeX and the distances are marked. Fig 2 uses the convention colours (force red, acceleration orange) and the two panels are separated. Graphs have axes with units, distinct data points, and a fitted line, with the extrapolation dashed in fig 4.
- The calculation layout follows the order principle, equation, substitution, result, and the answer is boxed and set apart. No clipping at 390 px in the captures I opened.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
