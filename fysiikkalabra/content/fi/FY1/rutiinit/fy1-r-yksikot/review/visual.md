VERDICT: PASS
CONTENT-HASH: 79ac950819660a4c

## Blocking
(none)

## Polish
- [Minor] ms-kmh, Muunnos (fi/en/fi-easy): the nested fraction `\dfrac{10^{-3}\,\text{km}}{\dfrac{1}{3600}\,\text{h}}` is the heaviest formula of the template and the least readable (small stacked 1/3600 under a fraction). It fits at 360 px but is dense; `\dfrac{10^{-3}\,\text{km}}{3600^{-1}\,\text{h}}` or an inline "1 m = 10^{-3} km, 1 s = 1/3600 h" would read easier.
- [Minor] min-s, kysymys/tilanne fi: "Kokeessa ajanotto näyttää ajaksi 9,3 min." is stilted; e.g. "Ajanotto näyttää kokeessa ajaksi ..." or "Kokeen kesto on ...". The same in fi-easy.
- [Minor] fi, "Ilmoita tilavuus yksikössä L": Finnish textbooks usually write litre as l (or dm³); L is acceptable SI but check against the course's unit style (for science/pedagogy).
- [Minor] Shared JS (not the template): the unit span beside the input shows plain text (µ upright), prose renders \mu italic in KaTeX. Visible only for µm (in fy1-r-etuliitteet); here n/a. Hyphenation of English words in the solution (fig-ures, big-ger) at 360 px is a shell property.

## Checked
- Rebuilt the harness from the current content (the first harness held older text), 20 random loads x 3 languages x widths 360, 390, 640, 768, 1024, 1280 with solutions open: no horizontal scroll, no clipped KaTeX (right edge beyond viewport/card), no .katex-error, no raw {{ or $.
- Screenshots opened: fi 360 (two cards), fi 1280, kmh/ms-kmh card fi 360, g/cm3→kg/m3 card en 360, volume cm3→L fi 360; feedback (same-number error) fi and en 360.
- Decimal comma (fi, fi-easy) and point (en) consistent; units upright with thin space; every number in prose is LaTeX with its unit; question is a separate bold sentence; bold lead-ins consistent; controls 120x40 and 92x40 px, input 16 px font.
- Language read through for fi, en, fi-easy: no typos found.
