VERDICT: PASS
CONTENT-HASH: a7223b85e5df2a79

Full review, round 7: en unit (unit.md, unit.json, inquiry.json, teacher.md) together with the Sovella task set s1–s10. My round-6 PASS was for hash 63bbcdac556a018a (commit c0302db26). Since then the en unit has one changed line, in unit.md.

## Blocking
None.

## Polish
1. s10 c (solutions.md) and the reasonableness step of the inquiry task on the work done by a spring force (carried over from round 6): the first aligned row is a bare expression. The house rule "every chain shows what it computes" would prefer $v(8\,\text{s}) =$ and $\Delta E_\text{p} =$ as row openers. This is presentation only.
2. s8 c and s2 c (carried over from round 5): $3.6$ vs $3.7$, and about $\pm 20\,\text{kg/m}^3$.

## Checked
- The diff is only the tangent example, Substitution: `= 1.0\,\text{m/s}` became `= 1.0\,\dfrac{\text{m}}{\text{s}}`.
  - It is the same unit, written stacked.
  - The value, $(2.00 - 0.00)\,\text{m}/(3.0 - 1.0)\,\text{s} = 1.0\,\text{m/s}$, is unchanged and correct.
  - It matches the Finnish source (fi unit.md line 630: `1{,}0\,\dfrac{\text{m}}{\text{s}}`).
  - The Answer line still reads $v \approx 1.0\,\text{m/s}$. Mixing the stacked form and the slash form between the substitution and the answer does not change the meaning.
- Nothing else changed:
  - `git diff --stat c0302db26 HEAD -- content/en/units/fy9-mittaaminen` is empty.
  - `git diff HEAD -- content/en/units/fy9-mittaaminen` shows only this line, in unit.md.
  - The numeric checks of s1–s10 from rounds 5 and 6 stand.
- `practice.py check`: OK.
- `units.py hash fy9-mittaaminen --lang en` gave a7223b85e5df2a79, the hash in the packet.
