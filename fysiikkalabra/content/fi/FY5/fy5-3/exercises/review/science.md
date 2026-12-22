VERDICT: PASS
CONTENT-HASH: 5d77f8e0c894b7d4
SCOPE: delta added-exercise from a87d1199dc24605e base 16be6589b711

## Blocking

## Polish
- solutions.md:331 (L1-12 Järkevyys) — the range $r = 6357\ldots6378\,\text{km}$ uses the polar radius, which does not apply to someone standing on the equator. Keep only $T = 86\,164\ldots86\,400\,\text{s}$ ($464\ldots465\,\text{m/s}$), or call 6357 km a deliberately rough value.

## Checked
- The hash was c1fe3d3f7bf2174d at the start. Commit ab0cadbe95 then changed only the `10^6` feedback of L1-12. The broken `1{D}7\cdot10^{{6}}\,\text{{m/s}}` is now `1{,}7\cdot10^{6}\,\text{m/s}`. I re-judged the current file, and the hash 5d77f8e0c894b7d4 was the same in my final check.
- Physics: the model is the lesson's $v = 2\pi r/T$, with $r$ the equatorial radius from MAFY and $T = 24\,\text{h}$. The symbolic form comes before the numbers, and $T = 86\,400\,\text{s}$ is converted correctly. The scope is right: no angular quantities.
- Recomputed in one script:
  - ref 463,8 m/s, sidereal 465,1, polar 462,3 m/s, all in the decade $10^3$ under the factor-3 rule
  - the mental estimate $4\cdot10^7/9\cdot10^4 = 444$ m/s
  - 1670 km/h
- Distractors recomputed. Each one is wrong for the reason its feedback gives:
  - $r/T = 73{,}8$ ($10^2$)
  - $T = 1\,\text{h}$: 11 130 m/s ($10^4$)
  - dividing by 24 gives $1{,}67\cdot10^6$ ($10^6$)
- Exactly one option is correct. The answers.py asserts match the reference and the extremes.
- "Emme tunne sitä, koska nopeus on tasainen" is a fair simplification at this level (C). The normal acceleration of $0{,}034\,\text{m/s}^2$ is negligible.
