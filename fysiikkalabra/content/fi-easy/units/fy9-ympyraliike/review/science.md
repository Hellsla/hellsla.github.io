VERDICT: PASS
CONTENT-HASH: e2cdb719a8df5178

## Blocking
(none)

## Polish
1. inquiry `aineisto-geo`, solution, Vastaus: it claims three significant figures "koska kuvaajasta luettu nopeus on 3,07 km/s". A reading from the fy5-6/vr graph cannot carry three figures (the GPS task reads to two). Give two figures, $T \approx 24\,\text{h}$, the same as the GPS task.
2. s5 report text: "Terä oli ... 40,0 cm, koska siinä mitta pysyi parhaiten paikallaan". A uniform stick alone balances only at 50 cm. Either reword it or let the b model answer name it as one more flaw in the report.
3. inquiry `aineisto`, option 2 feedback: "ISS:n korkeudella ilmaa on lähes niin vähän, ettei se vaikuta". There is drag at ISS height and the station's orbit is raised now and then. Better: "vaikuttaa vain hitaasti, ja se jätetään mallissa pois".
4. s3 a hint 3: "$T = \tfrac{10T}{10}$" still uses T for two quantities (carried over from my last report). Write "(10 kierroksen aika)/10".
5. s5 a Järkevyys and b uncertainty: ±0,5 cm gives $114{,}3\,\text{g} \cdot 0{,}5/42 \approx \pm 1{,}4\,\text{g}$, not 1,5 g. "Noin" makes this acceptable.

## Checked
- I recomputed every answer from the task data with my own formulas, and they match tasks.json, inquiry.json and the solutions. Values: s1 444,6 N / 45,3 kg / 5,392 kN / 11,09 cm / d 32 kg; s2 7,438 km/s, 101,4 min, 31,50 kN (78 %), 25,41°, 2826 km, 43×, GEO slant range about 39 000 km; s3 1/T² column, k 1,95, m 0,1976 kg, T_min 0,4937 s (rounded up), extrapolation 4,1 against 2,78; s4 8,69 m/s², 21,0 s, 33 m/s, the key lands antispinward; s5 114,3 g; s6 22,76 m/s, 3696 N (6,28 mg), 11,21 m/s, 164,8 N, a 6 mg difference; s7 7707 m/s, 8,773 m/s², 83,9 kW, shadow θ 70,2° = 39 %; s8 75 m, 3,6 kN, 19,18 m/s; s9 382,6 N, H 331,3 N, V 14,7 N, 331,7 N at 2,5°, 29,08 kg, 270,5 N. Inquiry: GPS 11,86 h, GEO 23,99 h, poljin 72,41, lumilapio 142,8, puhelin 27,62 (rounded down to 27, the 0,41 check is right), tiedesatelliitti 98,43, kottikärryt 235,4. All mistake values reproduced.
- fi-easy matches fi exactly in answers, tolerances, mistakes, points and correct options. Part points equal the criteria sums, and the total is 142.
- Every choice item has exactly one correct option, and each distractor's feedback is right. Checked: the theory (with the condition on a_n for a varying speed), the derivations, GM/r and the 42 200 km check, friction terms, energy into internal energy, fit through the origin, and extrapolation stated. The tilanteet figure is to scale (N₂ = 2N₁) and so is geo (6,6 R; the antenna and satellite turn a quarter in 6 h). The fy5-6/vr points (26,56; 3,87) and (42,16; 3,07) fit the readings. The teacher.md numbers are right.

## Scores
Physics 5/5 · Quantitative 5/5 · Consistency 5/5 · Assessment 5/5
