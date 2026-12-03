VERDICT: FAIL
CONTENT-HASH: d26a4f3bcc899fbb

## Blocking
- **Major (A, assessment), sovella s7 c, criterion 3.** Task: "Calculate the speed of the sled at the bottom of the slope. How large would the speed be without friction?" Criterion (1 p): "Concludes that friction reduces the speed by about $21\,\%$: part of the potential energy becomes internal energy …". The task asks for two speeds only. It asks for no comparison and no explanation. A student who answers exactly what is asked loses a third of the points. (Recomputed: $1 - 5.0/6.325 = 20.9\,\%$, so the number itself is right.) Fix: add "Compare the speeds and explain the difference." to the task text, or replace the criterion with `units_precision`.

## Polish
- **Minor, sovella s7 and s8 tolerances.** `practice.py` reads tolerance as relative (`abs(got-v) > tol*abs(v)`). The values 0.5 (s7 b W, s8 d W), 1.0 (s8 c Ek), 0.4, 0.3, 0.2 and 0.1 were written as absolute amounts. For example, s8 c accepts any $E_\text{k}$ from 0 to 68 J, so the deterministic answer check is empty for these parts. Students see no effect, because tolerances above 5 % get no check field. Fix: use relative tolerances (≈0.02–0.06).
- **Minor, sovella s6 "Hyväksytään myös" vs s6 c rubric.** "with the kinetic energy alone … $0.87\,\text{MN}$" is accepted. The rubric has a 1-point criterion for exactly that term, and the reasonableness section calls leaving it out "a small but real mistake". Fix: say that the alternative loses the transfer point.
- **Minor, inquiry `aineisto` answer.** The rounding reason is "the difference of two nearly equal energies". But $0.03456$ and $0.02016\,\text{J}$ are not nearly equal. With velocities given to $0.001\,\text{m/s}$, the share is $41.7 \pm 0.4\,\%$. Fix: give the data-precision reason, or keep 41.7 %.
- **Minor, sovella s5 c, criterion 4.** It requires a kinetic-energy comparison to plan a test of *momentum* conservation. The task does not ask for that.
- **Minor, consistency.** s7 b/d and s8 c/d cite "chapter *Conservation of mechanical energy and the energy principle*". The real chapter title is "… and the work–energy principle". s8 b also says "impulse-momentum theorem" where the rest of the unit says "principle".
- **Minor, teacher.md icy-road extra.** "Reaction distance about 19 m" uses $t_\text{r} \approx 0.86\,\text{s}$ ($22.2 \cdot 0.86 = 19.1$) without stating it.

## Checked
One script recomputed every number from the task data with its own formulas. All of these agree with the solutions to the rounding shown:
- hook: $51\,200$, $0.80$, $41 \to 20\,\text{kJ}$
- air track: three collisions, $\Delta p$ $-1.7/-0.1/-1.4\,\%$, $E_\text{k}$ lost $1.7/25/41.7\,\%$, every mistake value
- the 6 predictions, 4 choices, 4 numerics and the 3 checks, with all their distractor values
- s1–s8 every part: s3 least-squares fit $0.864\,\text{s}$, $6.26\,\text{m/s}^2$, the line points $1.66$/$2.86$ and $85.6\,\text{m}$; s5 rel. changes $-11.9/-6.3/-3.7/-2.9\,\%$, which match one constant deceleration $\approx0.010\,\text{m/s}^2$ over $0.6\,\text{m}$; s6 $915.9\,\text{kN}$, $7.14\,\text{K}$
- points per part and in total: 124

Also checked:
- the catalog values of the figures fy4-8/palkit-asteikko (40/25 J), fy4-9/tarkistus-kolmio (900 N, 12 ms) and fy4-9/pysaytys (80 N 0.039 s, 20 N 0.157 s, equal areas 2.0 N s)
- the hook figure's arrows and bars are to scale
- model conditions are stated: momentum (external impulse), $E_\text{p}=mgh$, wind power below rated power, $Q=cm\Delta T$ with no change of state
- energy goes "into internal energy" throughout
- scope stays within FY4 + FY3 heat + FY1 graphs
- all data are labelled invented

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | All physics and numbers correct; one rubric criterion asks beyond the task |
| 6 Experimental reasoning (physics: models, uncertainty) | 4 | s3/s5 models, extrapolation and systematic error are sound; one wrong rounding reason |
