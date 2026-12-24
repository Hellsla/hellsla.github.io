VERDICT: PASS
CONTENT-HASH: 6af6ab6f8f434a0e

Delta review 2026-12-24 (changes origin/main 291637f6db → efa7904ce5 + the exponent d/d₁⸝₂ of the shield formula); other content not re-judged.

## Blocking
- None.

## Polish
- `unit.md` line 652: in one paragraph $d$ is now the thickness of the medium and, in $v = H_0 d$, the distance of a galaxy. Add “where $d$ is the distance of the galaxy”.
- Slides (`kalvot.json` line 130) still have $I = I_0 e^{-\mu x}$. Use $d$ there too.

## Checked
- Attenuation law I = I₀e^(−μd): the formula block, the variable list and the three sizes of the recognition chart (formula, dimension mark, aria-label) agree; the unit 1/m of μ and d₁⸝₂ = ln 2/μ are right.
- Searched the unit for every remaining x: none is left as a thickness in the text or the tasks.
- The shield formula corrected during this review (line 654): the dose rate is the initial value times (1/2)^(d/d₁⸝₂). This equals e^(−μd), because μ = ln 2/d₁⸝₂, and d is defined in the paragraph above. The change is right and removes an undefined x.
