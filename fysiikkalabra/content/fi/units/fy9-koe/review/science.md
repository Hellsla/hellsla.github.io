VERDICT: PASS
CONTENT-HASH: 586e4bf799647a02

## Blocking
None.

## Polish
- Koe, "Kokeen rakenne ja pisteytys": "Tehtävän enimmäispisteet ovat 15, 20 tai 30 pistettä" is the general rule for all reaaliaine exams. The physics structure listed right below it has no 30-point task (20 + 4 · 15 + 2 · 20 = 120). The hedge "voivat vaihdella" keeps this from being wrong, but the reader may expect a 30-point physics task. (6, consistency)
- Aineisto, the example of g: "Malli $h = \tfrac{1}{2}gt^2$" holds only for a drop from rest with negligible air resistance. "Ratkaise ensin symboleilla" states these conditions for $s = \tfrac{1}{2}at^2$; one clause here would match it. This is type C at this level, not B: "pudotusaika" implies a release from rest. (2)
- Carried from the previous report, no change: s1 Hyväksytään myös gives the precision of $214\,\text{W}$ as following from the a-part, but the limiting value is $18\,\text{N}$. In s3 c, the time $6{,}0\,\text{h}$ is a span the task sets and is exact.

## Checked
Full mode. Since db55e2dc70beaed5, unit.md changed and inquiry.json added three section ids. tasks.json, solutions.md, answers.py, figures.py and teacher.md are unchanged, and the previous report's checks on them still hold. I checked the new text in full.

Recomputed with my own formulas:
- Drop example: $v = \sqrt{2gh} = 9{,}90\,\text{m/s}$, which is $35{,}7\,\text{km/h} \approx 36\,\text{km/h}$. Two significant figures follow from $5{,}0\,\text{m}$.
- Time plan: $360 - 50 = 310 = 60 + 4 \cdot 35 + 2 \cdot 55$ min, and the points total 120.
- Worked example: $Q = 1{,}701 \cdot 10^7\,\text{J} = 4{,}73\,\text{kWh}$. The rough estimate gives $5\,\text{kWh}$, and a $2\,\text{kW}$ heater would need about $2{,}4\,\text{h}$.
- Slope figure: $2{,}48/4{,}0 = 0{,}62\,\text{m/s}$. The line's pixel ends give $0{,}619$.
- answers.py: s1 a–d, s2 c ($4{,}89 \cdot 10^{-7}\,\Omega\,\text{m}$), s3 c and s4 b agree with the earlier recomputation. `practice.py check` gives 61 points in all three languages.

Physics of the new text:
- Energy reasoning in answer B and in "Parempi": the work done by gravity equals the decrease in potential energy, so nothing is counted twice. The conditions are stated: no air resistance, start from rest, a zero level.
- The macro/micro explanation of gas pressure at constant volume is correct.
- Spring $(x, F)$ graph: the slope is $k$ in N/m and the area is the work done on the spring, which agrees with check-1's axes. In a $(t, v)$ graph the area is the displacement.
- Linearising $h$ against $t^2$ gives the slope $\tfrac{1}{2}g$.
- The six-point illustrative rubric has six items.
- The task-word table matches the inquiry's "määritä graafisesti" check.
- The YTL rules (lowest-scoring extra answers count, character limits, crossing into other subjects) are stated with their source.

No later-course physics was added, and no new guardrail wording was broken.

Unit hash 586e4bf799647a02 (`units.py hash fy9-koe`) at start and end.
