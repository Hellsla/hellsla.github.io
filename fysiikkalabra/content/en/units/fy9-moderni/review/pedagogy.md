VERDICT: PASS
CONTENT-HASH: 6af6ab6f8f434a0e

Delta review 2026-12-24 (changes origin/main 291637f6db → efa7904ce5 and the uncommitted exponent fix in unit.md); other content was not re-assessed.

## Blocking
none

## Polish
- kalvot.json (slide "Radiation and dose") still has $I = I_0 e^{-\mu x}$; change to $d$ with the same fix. (open)
- unit.md, same paragraph as the symbol definitions: $d$ is now the thickness, and two sentences later $v = H_0 d$ uses $d$ as a distance without saying so. Add "where $d$ is the distance of the galaxy". (open)

## Checked
- Recognition chart (card, icon, aria-label), attenuation law, symbol definitions and figures.json.
- Searched unit.md, inquiry.json, sovella and kalvot for the thickness symbol: inquiry and sovella use $d$; the dose-rate formula in unit.md is now $(\tfrac12)^{d/d_{1/2}}$ and no $x$ for thickness remains in unit.md; the remaining exception (kalvot.json) is listed above.
