VERDICT: FAIL
CONTENT-HASH: 9f5e24e712b27716

Full review, round 2 (44.3 a, Taitopolku, fi-easy). I judged the unit.md section *Taitopolku*, the three new inquiry tasks, the teacher.md timing, and the Sovella tasks s9 and s10 with their solutions and rubrics. s1–s8 are unchanged since the PASS at 79a94d9ff8ddcbdd.

## Blocking
1. **B, inquiry `tangentti-nopeus`, the feedback for mistake 1.243:** "Se on keskinopeus lähtöhetkestä vain, jos hissi lähtee korkeudelta $0\,\text{cm}$". The point $(7{,}0\,\text{s};\ 870\,\text{cm})$ lies on the tangent, not on the lift's $s(t)$ curve. So $870\,\text{cm}/7{,}0\,\text{s}$ is not the lift's mean speed even when $s(0) = 0$. The sentence would be true only if that point were also on the curve, and the text does not say so. It also blurs the unit's own rule that a tangent is read from its own points, not from measured points. Delete the sentence. For example: "Jaoit tangentin yhden pisteen korkeuden sen ajalla. Se ei ole nopeus hetkellä $4{,}0\,\text{s}$. Laske …". The fi version has the same sentence (in the fi-easy wording too) and needs the same fix. The 124.3 feedback is correct.

## Polish
- s9 a: $t_{10} = 9{,}0\,\text{s}$ has two significant figures, so $T = 0{,}90\,\text{s}$, not $0{,}900$. The same applies to $T^2 = 0{,}81$ in the table and in the `graph_points` detail. This has no effect on $g$.
- Taitopolku: "Interpolointi … on luotettavaa" holds only within a model that fits the data. "yleensä luotettavaa" would be safer.
- Taitopolku: the area $\tfrac{1}{2} \cdot 3{,}0\,\text{s} \cdot 1{,}5\,\text{m/s} = 2{,}25\,\text{m}$ is given with three figures from two-figure data. It is fine here as a check against the table value, but it could say so.

## Checked
I recomputed everything with my own formulas in one script (scratchpad `rc.py`), from the task text, not from answers.py.
- **Taitopolku example:** the data follow $s = 0{,}25\,t^2$, so the 6, 56 and 156 cm rows are correctly rounded. The tangent at 2,0 s passes through (1,0; 0) and (3,0; 2,00) and gives 1,0 m/s. The check with the 1,5…2,5 s chord gives 1,00 m/s. $a = 0{,}50\,\text{m/s}^2$ and $v(3) = 1{,}5\,\text{m/s}$. The area 2,25 m equals $s(3)$. In the analysis table the units are $[y]/[x]$ and $[y]\cdot[x]$, and they are correct. The validity-range text (elastic limit, large swing angle, car stopping) is correct. pysähdy: 6,0 J.
- **Inquiry:** `tangentti-nopeus` gives 1,5 m/s, and the mistakes 150 and 124.3 are what they claim. `tyo-pinta-ala` gives 0,48 J; the mistakes 48 N·cm, 0,54 and 0,72 are right, and so is the spring-energy check (k = 75 N/m). `koevastaus`: 36 m and 2,0 m/s²; the criteria match the model answer.
- **s9:** $k = 4{,}039\,\text{s}^2/\text{m}$, $b = -0{,}0027\,\text{s}^2$, line values 0,805 and 3,228 s², $g = 9{,}78\,\text{m/s}^2$, $T(1{,}50\,\text{m}) = 2{,}46\,\text{s}$ (2,4–2,5 accepted). The round-1 fixes are correct: large angle → slope grows → $g$ too small, the `units_precision` detail now says 9,78, and the links point to fy5-9.
- **s10:** $a = -2{,}986$ ($-2{,}96$ for 3…6 s), the stop at 7,02 s, 67,5 m by rectangle plus triangle and by the trapezoid rule, 37,5 m, $v(8) = -2{,}92\,\text{m/s}$ with 2,99 substituted. The b answer now gives one value with a matching reason.
- Rubric points add up (12 and 12). The scope (FY1, FY4, FY5) is allowed in FY9.
- The hash was 9f5e24e712b27716 at the start and at the end.
