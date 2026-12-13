VERDICT: FAIL
CONTENT-HASH: 06c31daf122af260

## Blocking
- [Major] hp-kpa/bensiini (fi and fi-easy) — "Neste on tankin pohjalla syvyydellä $h$ pinnasta" says the liquid is at the bottom, not that the bottom is at depth h; the en text is right ("The bottom of the tank is at a depth of..."). The question asks for the pressure at the bottom, so the situation is ambiguous. Fix: "Tankin pohja on syvyydellä $ {{h}}\,\text{m}$ nesteen pinnasta."

## Polish
- [Minor] hp-syvyys/torni (fi, fi-easy) — "Vesitornin vesisäiliön pinnasta alas mitattuna vesi aiheuttaa putkessa paineen" is clumsy. Suggestion: "Vesitornin putkessa vesi aiheuttaa paineen $ {{p}}\,\text{kPa}$ syvyydellä, joka mitataan säiliön vedenpinnasta alaspäin."
- [Minor] hp-kpa error hp-kpa-pascaleina / hp-vesi-pascaleina — "Jaa se luvulla 1000" gives the fix directly; consider a hint without the operation.

## Checked
- Template, texts in three languages and the packet's ranges. Script checks: placeholders and LaTeX the same; decimal comma/point by language; units in LaTeX with a thin space.
- Error values by hand (ei-tiheyden-muunnosta, pascaleina, ilman-g: all match their formulas and feedback); contexts are realistic (oil 1.5–4 m, sea up to 90 m, <1000 kPa).
- Seven steps present; fi-easy cut like fi.
