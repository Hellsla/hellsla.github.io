VERDICT: PASS
CONTENT-HASH: 32211944e22a42fd

Audit (full), round 1, en. I recomputed every number in unit.md, inquiry.json, teacher.md and the nine Sovella tasks in one script from the task data, using my own formulas: about 95 values. All agree with answers.py and the texts within rounding (geostationary r = 42 157 km, h = 35 786 km, v = 3.07 km/s; s3 least-squares fit k = 1.950 N·s², b = 0.034 N). The rubric points add up to 142 as teacher.md says: 7 × 15 + 20 + 17, and every part's criteria sum to its points. I checked the NASA page live: "370–460 km" and "735,000 kW-hours … per year" are both there. I also rendered fy5-6/vr from its source.

## Critical
None.

## Major
None.

## Minor
1. **inquiry.json `aineisto`, solution "Reading the graph" (6, consistency).** The solution reads "$r \approx 26.6$" and "$v \approx 3.87\,\text{km/s}$". The graph has gridlines every $5000\,\text{km}$ ($37\,\text{px}$) and every $1\,\text{km/s}$ ($27\,\text{px}$), so $0.01\,\text{km/s}$ is about $0.3\,\text{px}$ and cannot be read. These are the catalogue values, not readings. The solution's own precision note ("about two figures") and hint 3 ($3.9 \cdot 10^{3}\,\text{m/s}$, which gives $11.90\,\text{h}$) disagree with it. Fix: read $r \approx 26.5$ (between 25 and 30) and $v \approx 3.9\,\text{km/s}$ (just below 4), which gives $T \approx 11.9\,\text{h} \approx 12\,\text{h}$, the same as the hint.
   **The tolerance is not a problem.** `tolerance` is relative (`inquiry.py` line 127, `virhe.js` `flJudge`), so $0.07$ means $\pm 7\,\%$ = $\pm 0.84\,\text{h}$, not $\pm 0.07\,\text{h}$. Every reasonable reading (r 26–27, v 3.8–4.0) gives 11.34–12.40 h, and all of these are accepted. The stored $11.98$ is a little off the real $11\,\text{h}\,58\,\text{min} = 11.97\,\text{h}$ (the figure itself uses 718 min, which gives 11.97 h). This is harmless.
2. **unit.md § Uniform circular motion (B).** The page says "at the highest and the lowest point of the path there is no force along the tangent". That is true only when no friction or drive force acts, as in a loop driven by gravity. It is false for a car braking in a dip. Fix: add "when only the weight and the normal force act".
3. **s4 a (7, assessment).** The rubric asks for $\gamma\tfrac{M}{(R+h)^2} \approx 8.7\,\text{m/s}^2$, but the task gives neither $M$, $\gamma$ nor $R$. Fix: give $R$, or add a `### Hyväksytään myös` with $g\left(\tfrac{R}{R+h}\right)^2 \approx 8.69\,\text{m/s}^2$.
4. **teacher.md § Using the starting-level test (6).** It says the error of question 5 ($1/r$ instead of $1/r^2$) "is taken up again in *The period of a science satellite*". That task practises $r = R + h$ and never uses $1/r^2$. The place that does is s2 b, whose common mistake is "without squaring, 88 %". Fix the pointer.

Everything else is right: definitions, free-body diagrams (no centrifugal force anywhere; friction is static friction; the s9 hinge force points away from the wall), "internal energy" in s6, weightlessness as free fall, extrapolation and uncertainty in s3 d, and the systematic and random errors in s5 b. Every distractor in the inquiry is really wrong, and its feedback is correct.

## Scores
- 1 Physics and mathematical correctness: 5
- 4 Exercise quality (physics): 4
- 6 Experimental reasoning (physics: models, uncertainty): 5
