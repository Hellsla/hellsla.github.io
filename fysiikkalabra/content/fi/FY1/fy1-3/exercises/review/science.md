VERDICT: PASS
CONTENT-HASH: a36991c6e4d21630

## Blocking

## Polish
- content/fi/FY1/fy1-3/exercises/exercises.json:333 — The relative tolerance 0.3 accepts −1,20 % … −2,23 %. Accepting "−2 %" needs only |−2 − (−1,714)| / 1,714 = 0,167, so 0.17 was enough. No common mistake falls in the wider band: a sign error gives +1,7 % and dividing by a delay gives about 33 %. The reading as denominator gives −1,744 %, which is accepted either way. So 0.3 is harmless, only looser than needed. Fix if you like: set it to 0.17 or 0.2.

## Checked
- I recomputed from the task text. The start is 0,18 s late and the stop 0,12 s late, so Δt_sys = τ₂ − τ₁ = 0,12 s − 0,18 s = −0,06 s and t_oikea = 3,44 s + 0,06 s = 3,50 s. Then ε = −1,714 %. This matches answers.py:38–39 and the answer −1.714. The alternative denominator gives −1,744 %.
- Tolerance (relative, virhe.js `rel·|target|`) with 0.3: −2, −1,7 and −1,744 are all accepted. The sign is kept: +1,7 is outside.
- The new rounding reason in solutions.md (Vastaus) is right. The delays have two decimals, so their difference 0,06 s is known only to about ±0,005 s, which is one significant figure (about 8 %). That limits ε to one figure, −2 %. "Kaksi numeroa, −1,7 %, kelpaa myös" is consistent with the tolerance.
- The Järkevyys check still holds: 0,06 / 3,5 ≈ 0,017, and the sign is negative because the start delay is larger.
- Nothing else changed. The physics I passed earlier (L2-08, L3-03, L3-06) is untouched.
- The hash was a36991c6e4d21630 at the start and at the end.
