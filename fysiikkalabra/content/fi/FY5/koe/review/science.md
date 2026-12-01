VERDICT: PASS
CONTENT-HASH: 089ea515c7adfd26

## Blocking
None.

## Polish
- fy5-k6 a (precision): $t = 0{,}090\,\text{s}$ has two significant figures, but the Vastaus gives $333\,\text{m/s}$ and says nothing about rounding. The units_precision detail should also accept $3{,}3 \cdot 10^2\,\text{m/s}$, or the Vastaus should say why it keeps three figures (so that it can be compared with the line's value in d).
- fy5-k3 d (causality, C): "ympyräradalla pysyminen vaatii suuremman nopeuden" tells the result but not the cause. One clause would give it: as the satellite sinks, gravity does more work on it than the drag takes away.

## Checked
- I recomputed every number in my own script (scratchpad fy5koe.py) with independent models: moments about A for k2, and numpy least-squares fits for k4 and k6. Every value agrees with answers.py and the solutions: all of k2–k7, the k4 intercept and the radius of about $2{,}2\,\text{cm}$, and the k7 doses $150\,\%$ and $9{,}9\,\%$.
- Osa 1: each of the ten items has exactly one correct option. The distractors are real student errors, and each Perustelu says why they are wrong. The captured figures match: C is $-\sin$; the Doppler curve B is high, falls through $f_0$ at $t = 0$, then stays low.
- The two audit fixes hold. k4 b now says $T^2$ depends linearly on $l$ and is proportional to $L$; this matches d ($L = l + r$) and the formula in c's criterion. k3 c "nopeus Maan suhteen" agrees with the solution and the rubric.
- Force diagrams: the board's FBD has four forces, the bolt force points down, the arrows are to scale and $N$ is the longest. The camera has gravity only, with $\overline{v}$ and $\overline{a}$ drawn as separate non-force arrows; there is no centrifugal force.
- Model conditions are stated: small swing ($5^\circ$), point source, no reflections, a massless board in d, the echo modelled as a point source over $2d$, and the line through the origin justified. The k7 dose model and the 85/2006 values are stated as assumptions.
- Rubric criteria ask only what the tasks give. The points add up (15 per Osa 2 task, 20 per Osa 3 task). Alternative methods are accepted. Everything is within FY5 scope.
