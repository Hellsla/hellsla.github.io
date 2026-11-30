VERDICT: PASS
CONTENT-HASH: 80035050b94d69e0

Audit (report only) of the fi-easy unit fy9-liike on current main: unit.json, unit.md, inquiry.json, exit-ticket.json, teacher.md, sovella/tasks.json, sovella/solutions.md, against the approved Finnish content/fi/units/fy9-liike/.

## Blocking
None.

## Polish
- [Minor, B, Finnish-source] inquiry.json `tangentti`, feedback on the correct option: "Kun kappale kiihtyy levosta, sen nopeus on kaksi kertaa niin suuri kuin keskinopeus." This is true only for constant acceleration. The prompt says "kiihtyy levosta" without "tasaisesti". The Finnish text has the same gap ("Levosta kiihtyvällä nopeus on kaksinkertainen…"). Fix in both: "Kun kappale kiihtyy levosta tasaisesti, …".
- [Minor, B, Finnish-source] unit.md figure `kartta`, last row "matka nopeuskuvaajasta → pinta-ala" (aria-label "Matka nopeuskuvaajasta"). The area gives the displacement. It equals the distance only when the motion does not reverse. The text beside the figure, the key concept and lt-6 all say siirtymä. Fix: "siirtymä nopeuskuvaajasta", or add "(suunta ei vaihdu)".

## Checked
1. The fi-easy and Finnish versions compared by script: every JSON non-string value (correct flags, answers, units, tolerances, points, mistake values) is identical. Every number in every JSON string matches, and every LaTeX formula matches field by field. In unit.md, solutions.md and teacher.md every math block matches section by section. The simplified text keeps all model conditions: constant acceleration, straight-line motion, "ilmanvastus pieni", x0 = 0 for proportionality, the sign rule for speeding up and slowing down, and g at the top of the flight.
2. The fi-easy prose was read for causal steps and analogies: the slope/area rule, area = Σ v·Δt, distance vs displacement, keskinopeus vs keskivauhti, equal-speed vs meeting (tarkistus-3, s1 c, s8), and the circular reasoning in s5 b. Also the camera scale error in s6 c (apparent size ∝ 1/distance, correction ×3,30/3,00) and extrapolation in s3 d. All are correct. I found no rewording that is wrong. The key concepts added only in fi-easy (siirtymä, kiihtyvyys, kulmakerroin, pinta-ala, kohtaaminen) are correct.
3. One Python run recomputed 38 values from the task data with my own formulas. These include the inquiry answers (450 m, 22,5 m, 46,77 m, 8,0 s, −1,81 m/s, 16 m, 30 km/h) and s1–s8, for example s1 c 17,5 m, s1 d 307 m, s2 b 0,625 s / 7,08 m, s3 b −0,645 m/s², s3 c 481 m, s4 b 81,8 km/h, s4 c 0,6 and 18 km/h, s5 0,74…1,22 m/s², s6 c 9,77 m/s², s6 d 8,92 m/s², s7 and s8. All agree with the text and answers.py, and rounded answers fall inside the tolerances.
4. Every correct option is uniquely correct, and every distractor's feedback has the right physics. Rubric points add up to each part's points. One note for pedagogy, not physics: s7 totals 14 points, the others 15 (s3: 20).

## Scores
physics and mathematical correctness 5 · experimental reasoning and data analysis (models, uncertainty) 5
