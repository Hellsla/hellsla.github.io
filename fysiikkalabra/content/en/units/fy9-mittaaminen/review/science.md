VERDICT: PASS
CONTENT-HASH: 3c83167fcb698441

Full review, round 4 (work queue 44.3 a): en unit (unit.md, inquiry.json, teacher.md) together with the Sovella task set s1–s10. The changes since 059fa9d5cce35da7 (commit 3491af6133: s8 initial speed, s6 d wording, quotation marks in unit.md) were judged, and the changed numbers were recomputed.

## Blocking
None.

## Polish
1. s8 c, rubric `error_sources`: the detail lists the quadratic-fit numbers ($g \approx 9.77\,\text{m/s}^2$, $0.4\,\%$). It could say that recognising the initial speed and the direction of its effect is enough for the point, and that the fit itself is not required.
2. s2 c (carried over from round 3): "about $\pm 20\,\text{kg/m}^3$" is a coarse rounding of $2\,\%$ of $783\,\text{kg/m}^3$ ($\approx 16$).

## Checked
- I wrote my own numpy script and compared it with answers.py and the solutions:
  - s8, linear $(t^2, s)$ fit: slope $5.175$, intercept $0.0100\,\text{m}$, $g = 10.35\,\text{m/s}^2$, maximum residual $0.008\,\text{m}$.
  - The residuals are negative at both ends and positive in the middle, so the points really are concave, as part a now says.
  - s8, quadratic fit of $s(t)$: $4.884\,t^2 + 0.1257\,t + 0.0013$, so $g = 9.77\,\text{m/s}^2$, $v_0 = 0.126\,\text{m/s}$ and the difference is $0.43\,\%$. The quadratic residuals are at most $0.0024\,\text{m}$.
  - Consistency: $v_0/g = 0.013\,\text{s}$ after release, which gives a drop of $0.8\,\text{mm}$. This agrees with $s_0 \approx 0.001\,\text{m}$ and the first reading $0.002\,\text{m}$.
  - Physics: $v_0\sqrt{t^2}$ is concave in $t^2$, so the fitted line is too steep and its intercept is positive. The new explanation, "error of the model", is correct, and it accounts for the whole difference.
  - The task text now states that the ball already has a speed in the first frame. Hints, criteria and the model answer of part a now say "approximately" consistently, and there is no leftover "from rest".
  - s8 points still add up: a 5, b 5, c 4.
- s6 d: $p(V+V_0)$ varies by $0.50\,\%$ with $V_0 = 1.8\,\text{ml}$ and by $0.52\,\%$ with the fitted $1.772\,\text{ml}$. "About half a percent" is correct, and the round-3 "less than half a percent" was not.
- unit.md: the diff only changes quotation marks, with no change of content.
- The rest of the set is unchanged from round 3, and its numbers (s1–s10, inquiry numeric answers) agree with answers.py as reported then.
- `practice.py check` OK.
- Scope: earlier-course content only. The quadratic fit is offered as an improvement or check, not as a requirement.
- The content hash was the same at the start and at the end.
