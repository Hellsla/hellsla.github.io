VERDICT: PASS
CONTENT-HASH: f0037e4097578369

## Blocking

None.

## Polish

None.

## Checked

- Second delta (text only): the fi-easy answer line has only a grammar fix ("tarkkuutta kertovaa numeroa"); no physics changed.
- Every hand-computed test (6) recomputed from my own formulas with exact fractions: all match.
- All 300 rows recomputed the same way: answer, sn and every error value agree. No error value lies within the 2 % answer tolerance (closest 15.4 %).
- Speeds 30–120 km/h, moped at most 45 km/h, reaction times 0.7–2.0 s, decelerations 3–9 m/s² (bus and moped at most 6): all sensible.
- Formula v₀t_r + v₀²/(2a), with km/h divided by 3.6, is right; a is given as a positive deceleration. The check 2a(s − v₀t_r) ≈ v₀² is right.
- Each feedback names the error that gives its value; "average speed during braking is v₀/2" is right for uniform braking. fi, en and fi-easy agree.
- Picture: constant v₀ until t_r, then a straight line to zero at t_r + t_j; areas s_r and s_j. Consistent.
