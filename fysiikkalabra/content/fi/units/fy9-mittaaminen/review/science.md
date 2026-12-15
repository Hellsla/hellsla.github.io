VERDICT: PASS
CONTENT-HASH: 877fbf294b61c65a

Round 6. Since the round-5 PASS (41028175406a58f6, commit c183fe06e), only the math layout has changed (`git diff c183fe06e HEAD`). Long formulas were split into `aligned` rows in four places: inquiry "Työ pinta-alasta" (the Järkevyys step), inquiry "Kirjoita koevastaus" (the model answer's check), and Sovella s9 c and s10 (the model answers and one criterion detail each). Everything else is as it was when it passed in round 5.

## Blocking
None.

## Polish
- Carried from round 5, unchanged: in s8 b, Hyväksytään myös, a student who uses the accepted quadratic fit is still marked on the uncertainty criterion against extreme lines on $(t^2, s)$.

## Checked
I recomputed every changed value with my own formulas:
- **Työ pinta-alasta, Järkevyys:** $k = 3{,}0/0{,}040 = 75\,\text{N/m}$. Spreading $\tfrac12 \cdot 75\,\text{N/m}$ over both terms gives $\tfrac12 k(0{,}120)^2 - \tfrac12 k(0{,}040)^2 = 0{,}540 - 0{,}060 = 0{,}48\,\text{J}$, the same as the trapezoid value $6{,}0 \cdot 0{,}080 = 0{,}48\,\text{J}$. The minus sign is on the second row, where it belongs. The unit $\tfrac{\text{N}}{\text{m}}$ is now written $\text{N/m}$, which is the same unit. The comparison value $0{,}54\,\text{J}$ for the full $0$–$12\,\text{cm}$ is unchanged.
- **Koevastaus:** the check $\tfrac12 \cdot 2{,}0 \cdot 6{,}0^2 = 36\,\text{m}$ is unchanged and equals the triangle area $\tfrac12 \cdot 6{,}0 \cdot 12 = 36\,\text{m}$.
- **s9 c model answer:** $4{,}04 \cdot 1{,}50 - 0{,}003 = 6{,}057 \approx 6{,}06\,\text{s}^2$, so $T = 2{,}46 \approx 2{,}5\,\text{s}$. The −0,003 term is still there.
- **s9 c criterion:** $4{,}04 \cdot 1{,}50 = 6{,}06$. As before, it leaves out the intercept, which does not change the value at the stated precision.
- **s10 model answer:** $15{,}0 - 2{,}99 \cdot 6 = -2{,}94 \approx -2{,}9\,\text{m/s}$. The sign and the conclusion (the car would reverse, i.e. extrapolation beyond the model's range) are unchanged.
- **s10 criterion:** $15{,}0 \cdot 2{,}0 + \tfrac12 \cdot 15{,}0 \cdot 5{,}0 = 30{,}0 + 37{,}5 = 67{,}5\,\text{m}$, unchanged.

Other checks:
- **Diff by character:** apart from the `aligned` markup, row breaks and the $\tfrac{\text{N}}{\text{m}} \to \text{N/m}$ notation, no digit, sign or unit changed.
- **en and fi-easy:** they carry the same re-cut with the same values (decimal point in en).
- **practice.py check:** OK.
- **Content hash:** `units.py hash fy9-mittaaminen --lang fi` gave 877fbf294b61c65a at the start and at the end.
