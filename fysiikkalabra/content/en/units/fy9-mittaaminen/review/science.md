VERDICT: PASS
CONTENT-HASH: aa8a202468d79f74

Full review, round 2 (work queue 44.3 a): en unit with the skill path (Taitopolku), the recognition chart with pictures, three new inquiry tasks, teacher.md at 90 min and the new Sovella tasks s9 and s10; s1–s8 recomputed again.

## Blocking
None.

## Polish
1. s9 a (solution table and criterion 1): $t_{10} = 9.0\,\text{s}$ has two significant figures, so $T = 0.90\,\text{s}$ and $T^2 = 0.81\,\text{s}^2$, not $0.900$ and $0.810$. This does not change the answer.
2. s10 a, reasonableness (solution and rubric): $3\,\text{m/s}^2$ is moderate braking. Emergency braking on a dry road is about $7$–$9\,\text{m/s}^2$, and the driver here "notices an obstacle". "Moderate braking, clearly below $g$" would be safer.
3. Recognition chart, "uncertainty of the slope" picture: the gentlest line $k_2$ passes well below the last point. Extreme lines should still pass through every point's error bar. It is a pictogram, not stated to scale.

## Checked
- One independent script (numpy fits, my own formulas) against answers.py: s1–s10 and the inquiry numbers all agree. s9: $k = 4.039\,\text{s}^2/\text{m}$, $b = -0.0027\,\text{s}^2$, $g = 9.78\,\text{m/s}^2$ (read points $0.805$ and $3.228\,\text{s}^2$ give $9.78$), $T(1.50\,\text{m}) = 2.46\,\text{s} \to 2.5\,\text{s}$. s10: $a = -2.99\,\text{m/s}^2$ (least squares over rows 2–6 s gives the same), trapezium area $67.5\,\text{m}$ equals the rectangle plus the triangle, the stop at $7.02\,\text{s}$, $v(8\,\text{s}) = -2.9\,\text{m/s}$. `practice.py check`: OK, 140 points.
- s9 physics: linearising to $T^2 = (4\pi^2/g)L$, the small-amplitude condition stated, and the direction "large amplitude → longer $T$ → larger slope → $g$ too small" is correct. s10: the reaction-time rows, the range of validity and the negative-speed extrapolation are correct. The rubric points match the part points.
- Skill path worked example: the table fits $s = 0.25t^2$. The tangent at $2.0\,\text{s}$ through $(1.0;\,0.00)$ and $(3.0;\,2.00)$ gives $1.0\,\text{m/s}$, which is correct, and the check by the average over $1.5$–$2.5\,\text{s}$ is also correct. The area $\tfrac12 \cdot 3.0 \cdot 1.5 = 2.25\,\text{m}$ equals $s(3.0\,\text{s})$. Both figures are to scale (I checked their pixel coordinates). The Pysähdy answer $6.0\,\text{J}$ is correct.
- Inquiry: tangent $1.5\,\text{m/s}$; the mistakes 150 (cm/s) and 124.3/1.243 ($870/7.0$) and their feedback are correct. Spring work $0.48\,\text{J}$ (½k·Δx² check, $k = 75\,\text{N/m}$); the distractors 0.54 (triangle 0–12 cm) and 0.72 ($9.0\,\text{N} \cdot 0.080\,\text{m}$) are correct. Exam answer: $36\,\text{m}$, $2.0\,\text{m/s}^2$.
- Scope: earlier-course content, which fits FY9 review.
- The content hash was the same at the start and the end.
