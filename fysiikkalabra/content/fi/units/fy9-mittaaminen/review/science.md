VERDICT: PASS
CONTENT-HASH: 61359bd1471ea67e

Full review, round 2: unit.md, inquiry.json, teacher.md, Sovella tasks s1–s10 with rubrics, solutions.md and answers.py.

## Blocking
- none

## Polish
- inquiry `tangentti-nopeus`, mistakes 124.3 and 1.243: $(7{,}0\,\text{s};\ 870\,\text{cm})$ is a point on the tangent, not the lift's height, so "yhden pisteen korkeuden" and "keskinopeus lähtöhetkestä vain, jos hissi lähtee korkeudelta $0\,\text{cm}$" are misleading. Better: "Jaoit tangentin yhden pisteen $s$-arvon sen ajalla; se ei ole nopeus hetkellä $4{,}0\,\text{s}$."
- s10 b: "$67{,}5\,\text{m}$, kolme merkitsevää numeroa kuten nopeuksissa", but the times $2{,}0$ and $5{,}0\,\text{s}$ have two figures. The rubric accepts both 68 and 67,5.
- teacher.md calls *Auton jarrutus* a tangent task, but it reads the slope of a line.

## Checked
- **Round 1 fixes are correct.** s9 c: a large amplitude makes the slope grow and $g$ too small (factor 1,035 at 30°, the same for every $L$). s9 b rubric: 9,78. s10 c: $15{,}0 - 2{,}99 \cdot 6 = -2{,}94$. s10 b has one answer. The s9 links point to fy5-9.
- **Recomputation:** my own fits, and extreme lines found by enumerating lines through the error-bar ends.
  - s1: 7,29 m/s, 26,3 km/h, Δv 0,123.
  - s2: 102 ± 2 µm, 79,85 g/m², 783 kg/m³.
  - s3: k 0,918, b 118,6 g. The 60 ml point is 9,7 g above the line (the others are within 0,7 g). My extremes are 0,904 and 0,934 (text: 0,908 and 0,932; the rubric accepts 0,01–0,02). Mass 1378 g.
  - s4: 1,0205; 750 g.
  - s5: 0,477 m/s, 0,358 m; extremes 0,464 and 0,492; origin fit 0,6341.
  - s6: pV 2269 → 2454; C 2,603 J; V₀ 1,77 ml; n 1,06·10⁻³ mol; p(V+V₀) between 2595 and 2608.
  - s7: 29,98 N/m; extremes 28,85 and 31,31; x-intercepts −0,20 and +0,27 cm; 15,0 ± 0,6 cm. The two fit directions give 29,9 and 30,0.
  - s8: slope 5,175; extremes 5,094 and 5,242; g 10,35 ± 0,15; frame interval 0,0514 s.
  - s9 and s10: as in round 1.
  - All agree with answers.py. The s7 and s8 data match the fy5-8 and fy4-2 figures.
- **Inquiry:** every correct option and distractor feedback. Numeric answers 2,7 %, 79 N/m, 1,24 m/s², 10,0 min, 1,5 m/s, 0,48 J, 28 kg/m³. The worked example's tangent and area agree.
- The texts follow the measurement guardrails. Scope: FY1 and FY3–FY5.
- Hash 61359bd1471ea67e (`units.py hash`) at the start and the end.
