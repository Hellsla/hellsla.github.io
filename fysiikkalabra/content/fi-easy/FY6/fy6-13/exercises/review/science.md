VERDICT: PASS
CONTENT-HASH: 522bf8118fb7e756
SCOPE: delta added-exercise from c367bdde3ea32b84 base 59cea5741c08

## Blocking

## Polish
- exercises.json fy6-13-L1-11 text — the rounding rule added in this version (not in the Finnish text) uses the example "$4{,}5$ antaa $10^{1}$", which is exactly the answer's factor and cues the correct choice before any calculation — use an example that is not the answer (e.g. "$6$ antaa $10^{1}$, $2$ antaa $10^{0}$") or drop the example, as the Finnish text does.

## Checked
- fy6-13-L1-11 (fi-easy): answer $10^{1}\,\text{J}$, tolerance, level, choice texts and correct flags equal the Finnish exercise; data $100\,\mu\text{F}$, $300\,\text{V}$ and every number in feedback and solution equal the Finnish ones (scripted comparison).
- The added rule (factor under 3 → down, else up) matches R1 and the solutions.
- Recomputed: $W = \tfrac12 CU^2 = 4{,}5\,\text{J}$ → $10^{1}\,\text{J}$; R1 holds (4,5), R2 holds (extremes 3,28…5,99 J, same decade).
- Distractors: $\tfrac12 CU = 0{,}015\,\text{J}$, $C = 10^{-5}\,\text{F}$: $0{,}45\,\text{J}$, $C = 0{,}1\,\text{F}$: $4{,}5\cdot10^{3}\,\text{J}$, each in its stated decade; car lift $4500/(1000 \cdot 9{,}81) = 0{,}46\,\text{m}$ right.
- Solution: formula first, conversion $100\,\mu\text{F} = 10^{-4}\,\text{F}$, apple comparison ≈ 1 J correct.
