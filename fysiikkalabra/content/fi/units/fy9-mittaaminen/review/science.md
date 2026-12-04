VERDICT: FAIL
CONTENT-HASH: 91a369bd9f97a0dc

Full review, round 1 (44.3 a, Taitopolku): the unit.md section *Taitopolku*, the three new inquiry tasks, the new Sovella tasks s9 and s10 with their solutions, rubrics and answers.py. s1–s8 have not changed since the PASS at 7a3b9bcc0537b512.

## Blocking
1. **A, s9 c (solution, rubric `assumptions`, hint 3):** "Suurella kulmalla … $(L,\ T^2)$-kuvaaja ei ole enää suora" is wrong. The large-amplitude correction depends only on the amplitude, not on $L$. With the same large angle for every length, $T^2$ stays proportional to $L$. The slope grows instead (about 3,5 % at 30°), so $g = 4\pi^2/k$ comes out too small. The points scatter only if the angle differs from row to row. Suggested wording: "jaksonaika on pidempi kuin malli antaa, joten kulmakerroin kasvaa ja $g$ saadaan liian pieneksi".
2. **A, s9 b rubric `units_precision`:** the detail says "$g \approx 9{,}8\,\text{m/s}^2$: kolme merkitsevää numeroa", but 9,8 has two significant figures. The solution's answer is $9{,}78$. Write $9{,}78$.
3. **A, s10 c (solution and the rubric's graph criterion):** "$15{,}0\,\text{m/s} - 3{,}0\,\text{m/s}^2 \cdot 6\,\text{s} \approx -2{,}9\,\text{m/s}$". The expression as written equals $-3{,}0\,\text{m/s}$. The value $-2{,}92\,\text{m/s}$ comes from $a = -2{,}99\,\text{m/s}^2$, so substitute $2{,}99$, or keep $3{,}0$ and give $-3{,}0$.
4. **A, s10 b solution:** "$s \approx 68\,\text{m}$ (tarkemmin $67{,}5\,\text{m}$), kolme merkitsevää numeroa" contradicts itself, because 68 has two figures. Give one answer with the matching reason. The rubric's "68 m tai 67,5 m" can stay.

## Polish
- s9 `links` `concept`/`transfer` and `skills` point to fy4-2 (*Kiihtyvyys*). The pendulum model is in fy5-9 (*Jousivärähtelijä ja heiluri*).
- The mistake value 124.3 in inquiry `tangentti-nopeus` is in cm/s, but the field asks for m/s. A student who makes that error would type 1,24. Add 1.243 as a value. "keskinopeus origosta" also assumes $s(0) = 0$, which a lift's height need not be.

## Checked
I recomputed everything in one script (scratchpad `recompute.py`) and compared it with answers.py.
- **s9:** $T^2$ column; fit $k = 4{,}039\,\text{s}^2/\text{m}$, $b = -0{,}0027\,\text{s}^2$; line values 0,805 and 3,228 s²; $g = 9{,}78\,\text{m/s}^2$; extrapolation $T(1{,}50\,\text{m}) = 2{,}46\,\text{s}$ (2,4–2,5 accepted); ratio 1,9.
- **s10:** $a = -2{,}986$ (3…6 s: $-2{,}96$); the line reaches zero at 7,02 s; trapezoid area 67,5 m equals the triangle and rectangle; braking distance 37,5 m. The data fit the stated model with noise.
- **Taitopolku example:** $s = 0{,}25t^2$; the tangent through (1,0; 0) and (3,0; 2,00) gives 1,0 m/s; the area is 2,25 m. The tangent and area figures are drawn from the same model and are to scale.
- **Inquiry:** 1,5 m/s; 0,48 J, with the mistakes 48, 0,54 and 0,72 and the spring-energy check; 36 m and 2,0 m/s²; pysähdy 6,0 J.
- **Rubric points** add up (s9 5+4+3, s10 4+5+3). Every criterion matches its part. Scope: FY1, FY4 and FY5 physics, allowed in FY9. The validity-range text and the analysis table are correct.
- Hash 91a369bd9f97a0dc at the start and the end.
