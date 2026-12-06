VERDICT: PASS
CONTENT-HASH: 0c10337e9c99bdd1

## Blocking

## Polish
- exercises.json (fy1-5-L2-09, option $10^{4}\,\text{s}$): the feedback names "auton vauhti otettu kävelyvauhdiksi". That error can be named, but students are unlikely to make it. A unit slip such as $5\,\text{km/h}$ read as $50$ would be likelier. Optional.

## Checked
- Both round-2 blocking findings are fixed. exercises.json:279: the $10^{7}$ feedback now gives $0{,}08\,\text{km/h}$. Recomputed: $180\,\text{km} : (7{,}776\cdot10^{6}\,\text{s} = 2160\,\text{h}) = 0{,}083\,\text{km/h}$.
- exercises.json:299: the $5\,\text{m/s}$ reason no longer says it "johtaisi" to $10^{4}$. $18\,\text{km/h}$ gives $10\,\text{h} = 3{,}6\cdot10^{4}\,\text{s}$, which is 0,28 of 36 h, so "alle kolmasosa" is right. The clause "vaikka tulos sattuisi pyöristymään samaan kymmenpotenssiin" is right: mantissa 3,6 ≥ 3 gives $10^{5}$.
- Recomputed reference: $t = s/v = 36\,\text{h} = 1{,}296\cdot10^{5}\,\text{s}$, so $10^{5}$. R1 holds (mantissa 1,3).
- R2 holds: the extremes $6$ and $4\,\text{km/h}$ give $1{,}08\cdot10^{5}$ and $1{,}62\cdot10^{5}\,\text{s}$. The assert in answers.py runs and passes.
- Every wrong option names a reasoning error and computes its result. $10^{3}$: ×60 instead of ×3600 gives $2160\,\text{s}$, and $10^{3}\,\text{s}$ would need $648\,\text{km/h}$. $10^{4}$: $50\,\text{km/h}$ gives $1{,}3\cdot10^{4}\,\text{s}$. $10^{7}$: ×3600×60 gives $7{,}8\cdot10^{6}\,\text{s}$.
- Reasons: exactly one is correct. The unit argument ($\text{km}^2/\text{h}$) and the "÷ gives hours" feedback are right.
- solutions.md L2-09: complete, solved symbolically before substituting. The walking-speed range $4\ldots6\,\text{km/h}$ is defensible, and the reasonableness check is a real check.
- L1-08 and L1-09: in the diff, only the units became LaTeX.
- The content hash is the same at the start and the end.
