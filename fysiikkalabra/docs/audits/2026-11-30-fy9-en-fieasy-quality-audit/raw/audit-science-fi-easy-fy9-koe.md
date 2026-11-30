VERDICT: FAIL
CONTENT-HASH: 23ca61e4623cbca8

Science audit, fi-easy (selkeä suomi) `fy9-koe`: unit.md, inquiry.json, teacher.md, Sovella tasks.json and solutions.md. Judged on `main` at 8b46ee0c. Counts: Critical 0 · Major 3 (1 new, 2 inherited) · Minor 8 (3 new, 5 inherited).

## Blocking
1. **Major (new in fi-easy, A, a definition).** `sovella/solutions.md` s3 a, Periaate: "Nettona tarkoittaa, että molempiin suuntiin siirtyvä energia lasketaan yhteen." Net transfer is the difference between the two directions, not their sum. The Finnish has no such gloss ("siirtyy nettomääräisesti lämpimämmästä kylmempään"). Fix, using the guardrail wording: "Nettona tarkoittaa, että lämpimästä kylmään siirtyvästä energiasta vähennetään kylmästä lämpimään siirtyvä energia. Lämpösäteilyä lähtee molemmista."
2. **Major (inherited, Finnish audit Major 2, consistency).** The hook says "Kumpikin saa vastaukseksi luvun $71$", but in the Tutki task Vastaus B ends with "$7{,}1\,\text{N}$". Fix as in the Finnish audit: make the hook the scooter case of the Tutki task.
3. **Major (inherited, Finnish audit Major 3).** The text gives "$k = \frac{\Delta y}{\Delta x}$", with $\Delta x$ horizontal. The `graph` figure labels the vertical leg "Δx = 2,48 m". Fix: say in the text that for a $(t, x)$ graph the slope is $\Delta x/\Delta t$, "pysty per vaaka".

## Polish
4. **Minor (new, B).** `unit.md` Sähköinen koe leaves out the Finnish caveat "Tämä on kokeen yleinen rakenne … vaihtelevat kokeesta toiseen, joten tarkista ajantasainen rakenne". The text now asks students to check only the allowed aids. Restore one sentence: "Rakenne voi vaihdella. Tarkista se lautakunnan ohjeista."
5. **Minor (new).** `teacher.md`: "FY7:n luvut eivät ole vielä sivustolla, joten FY7:n tehtävien palaute nimeää vain moduulin". This is false: the feedback of testi-19…21 links named fy7 chapters, and the Finnish teacher.md has no such line. Delete it.
6. **Minor (inherited, not flagged in the Finnish audit).** "Energia kuluu olomuodon muutokseen" (testi-9 feedbacks) and "energia kuluu jään sulamiseen" (s3 d) say energy is used up. Fix: "siirtyvä energia kasvattaa hiukkasten välistä vuorovaikutusenergiaa", as in the correct option.
7. **Minor (inherited).** s3 c treats the set span "6 h" as a two-figure value ("ajassa $6{,}0\,\text{h}$"). It is exact. The answer is still 1,5 W.
8. **Minor (inherited).** s4 c: "monta toistoa" does not reduce the meter's 0,001 kWh resolution limit.
9. **Minor (inherited).** testi-16 "pöytälamppu" is a mains lamp with a multimeter in series. Use a battery lamp.
10. **Minor (inherited).** The s2 b rubric gives no credit for a $(\sqrt{L}, T)$ graph.
11. **Minor (inherited).** The task points are 15, 16, 14 and 16, not the 15 or 20 the page teaches.

## Checked
- One script recomputed all 21 numeric answers with my own formulas: 14 inquiry items and s1 a–d, s2 c, s3 c, s4 b. It found 0 mismatches. It also checked the intermediate values: the s2 fit (k 4,026 s²/m, b 0,062 s², intercept −1,5 cm, g from one point 9,07 m/s², the read range 9,5–10,1 m/s²), the s1 share (0,119; 321 kJ at 18 %) and the kettle (97 s, 1,9 %). Every mistake value matches the error it names.
- Compared with the Finnish, every number, answer, tolerance, point and `correct` flag is the same.
- Conditions survive the simplification: constant acceleration and starting from rest, a phase change at constant pressure, $pV = nRT$ with V and n constant, the impulse argument and the third law. Energy wording follows the guardrail ("sisäenergiaksi", "vastusvoimat muuttavat sisäenergiaksi"). Every distractor is wrong and its feedback is right.

## Scores
- Dim 1, physics and mathematical correctness: 4
- Dim 4, exercise physics: 4
- Dim 6, models and uncertainty: 4
