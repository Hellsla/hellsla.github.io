VERDICT: FAIL
CONTENT-HASH: 8aad7ea09a5366aa

Full review (round 2): unit.md, unit.json, inquiry.json, teacher.md, Sovella set (tasks.json, solutions.md, answers.py, figures.py).

Blocking:
- A (6 consistency, 7 assessment): sovella/solutions.md, fy9-koe-s2 "Hyväksytään myös", first item: "kuvaaja $(L, R)$ eli akselit toisin päin". Under the convention this unit teaches (Kuvaajat: "$(t, x)$-kuvaajan pystyakselilla on $x$"; s4 d "$(m, \eta)$: vaaka-akselilla $m$"), $(L, R)$ is the model graph itself. The swapped graph is $(R, L)$. Fix: write $(R, L)$. The slope $A/\rho$ and $\rho = A/k$ after it are right.

Polish:
- teacher.md: "FY7:n luvut eivät ole vielä sivustolla … palaute nimeää vain moduulin" is no longer true. testi-19…21 link fy7-10, fy7-5 and fy7-4.
- s1 c and s3 c "Hyväksytään myös" accept $214\,\text{W}$ or $1{,}45\,\text{W}$ when the precision is justified by the a-result or the temperature change. That rewards a wrong justification, because $18\,\text{N}$ and $0{,}50\,\text{kg}$ limit those results to two figures. Better: accept one extra figure without the precision point.
- s1: $18\,\text{N}$ at $4{,}4\,\text{m/s}$ is about twice a typical road bike's drag (about $9\,\text{N}$). It is plausible on a rough road; not wrong.
- s2 d: the lead wires count in the intercept only if the voltmeter is connected outside the clips. The setup does not say where it is.

Checked: one script recomputed everything from the task data with my own formulas. Inquiry: the 24 test answers and every mistake value (each is what its feedback says), check-2, the hook, Vastaukset A/B (64·1,111 ≈ 71 N; B 4 p., A 1 p.) and pred-1…6. Unit: the worked example (4,73 kWh, 3 s.f.), the time budget (310 + 50 min) and the points (120). The graph is to scale (LSQ slope 0,619 m/s; line through (1,0; 1,02) and (5,0; 3,50)). Sovella: s1 (36,2 kJ; 134 W; 214→210 W; 263→260 kJ; 12 %, about 8 climbs), s2 (LSQ 2,490 Ω/m, intercept 0,409 Ω; ρ = 4,89·10⁻⁷ Ω·m; single point 8,93·10⁻⁷), s3 c 1,455 W and s4 b 86,2 % (97 s, meter step 1,9 %). Every tolerance holds the rounded answer and every rubric adds up (15/16/14/16). Each choice task has one correct option and its distractor feedback is right. The energy wording follows the guardrails. The changed Δx/Δt text is correct. answers.py agrees.
