VERDICT: PASS
CONTENT-HASH: a2f518cd9bdface3

Full review, round 3: unit.md, inquiry.json, teacher.md, Sovella tasks s1–s10 with rubrics, solutions.md and answers.py. Round 2 passed 61359bd1471ea67e; I recomputed the whole set again and checked the changes since then.

## Blocking
- none

## Polish
- none

## Checked
- **Changes since round 2 are correct.**
  - unit.md, Pätevyysalue: "yleensä luotettavaa" is a fair hedge for interpolation.
  - inquiry `tangentti-nopeus`: the feedback for 124,3 and 1,243 now says that $(7{,}0\,\text{s};\ 870\,\text{cm})$ is a point on the tangent and that the velocity is the tangent's slope. That matches the hint and the answer 1,5 m/s.
  - inquiry spring work: $\Delta x = 0{,}080\,\text{m}$, $W = 0{,}48\,\text{J}$. The units are written as N·m and N·cm.
  - teacher.md: *Auton jarrutus* is now described as the slope of a line, which is what it is.
  - s9: $t_{10} = 9{,}0\,\text{s}$ gives $T = 0{,}90\,\text{s}$ and $T^2 = 0{,}81\,\text{s}^2$, two figures, as the data have. The rubric, the solution and answers.py agree.
  - s10 a: about $3\,\text{m/s}^2$ is moderate braking, and emergency braking at $7$–$9\,\text{m/s}^2$ is a realistic range.
  - s10 b: both 67,5 m and 68 m are accepted, and the reason (the times have two figures) is correct.
- **Recomputation:** one script with my own least-squares fits, compared side by side with answers.py.
  - s1: 7,294 m/s, 26,26 km/h, Δv/v 0,123.
  - s2: 102 µm, 79,85 g/m², 783 kg/m³.
  - s3: k 0,918 g/ml, b 118,6 g; the 60 ml row is 9,7 g off the line; 1,50 l weighs 1378 g.
  - s5: 0,477 m/s and 0,358 m. Without the 1,5 s point, the origin fit gives 0,6341, which is the report's number.
  - s6: $V$ against $1/p$: C 2603 kPa·ml, $V_0$ 1,77 ml, $n = 1{,}06 \cdot 10^{-3}\,\text{mol}$ at 295,15 K.
  - s9: slope 4,039 s²/m, b −0,003 s², g 9,775 m/s², $T(1{,}50\,\text{m}) = 2{,}46\,\text{s}$.
  - s10: −2,986 m/s², 67,5 m, $15{,}0 - 2{,}99 \cdot 6 = -2{,}94\,\text{m/s}$.
  - s4, s7 and s8 data have not changed, and answers.py still gives 1,0205 and 750 g; 29,98 N/m and 15,0 cm; 5,175 and 10,35 m/s².
- **Other checks:** practice.py check passes. The points add up. The scope is FY1 and FY3–FY5. No measured data is invented beyond what the tasks call made up or read from a figure.
- `units.py hash` gave a2f518cd9bdface3 at the start and at the end.
