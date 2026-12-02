VERDICT: PASS
CONTENT-HASH: e892e684e54f0198

## Blocking

## Polish
- inquiry.json simulaatio.model, source_note — $d_0 = 119.0\,\text{AU}$ (Burlaga et al. 2019) against the scope note's 119.7 AU (carried over, not an error; the source is named).

## Checked
- Diff (inquiry.json:216): recomputed $d = d_0 + v(t - t_0)$ with $d_0 = 119.0\,\text{AU}$, $v = 15.341\,\text{km/s}$, $t_0$ = 2018-11-05, 1 AU = 149 597 870.7 km: 15 February 2026 gives 142.56 AU, so $142.6\,\text{AU}$ is right; naming the date removes the earlier "about 142.5" vagueness (1 Feb 142.44, 28 Feb 142.67).
- Same constants as `sim.js` (D0_AU = 119.0, V_KMS = 15.341, T0 = 2018-11-05), so the feedback agrees with what the simulation shows for that date.
- Consistency: the 1 January 2026 values elsewhere (142.2 AU, 19.7 h) recompute to 142.16 AU and 19.71 h; the table's 2026 row (5 November, 144.9 AU, 20.1 h) recomputes to 144.89 AU and 20.08 h.
- The comparison is still correct physics: JPL's 143.05 AU is Earth-probe, the model's is Sun-probe; they differ by 0.45 AU, inside the stated "at most about 1 AU", and the option stays the only correct one.
- Content hash `e892e684e54f0198` (--lang en) the same at the start and at the end of the review.
