VERDICT: PASS
CONTENT-HASH: 002dbea345a82798

## Blocking
None.

## Polish
1. solutions.md, fy7-s1 d (Järkevyys): the task gives no slit size. NYT: "Ero on paljon raon kokoa suurempi, joten magneetti erottaa isotoopit varmasti." -> UUSI: "Magneetti erottaa isotoopit, kun rako on selvästi tätä eroa kapeampi."
2. solutions.md, fy7-s5 d: the second order of 589 nm exists only below about 850 lines/mm. NYT: "Siksi tarvitaan lisäksi tiheämpi hila, jossa kulmat ovat suurempia, tai tarkempi goniometri." -> UUSI: "Siksi tarvitaan lisäksi tarkempi goniometri tai tiheämpi hila, jossa kulmat ovat suurempia (toinen kertaluku näkyy vain, kun viivoja on alle noin $850$ millimetrillä)."
3. solutions.md, fy7-s5 d: averaging the two sides removes the tilt error only to first order. NYT: "mikä poistaa hilan kallistuksen aiheuttaman virheen" -> UUSI: "mikä pienentää hilan kallistuksen aiheuttamaa virhettä"
4. solutions.md, fy7-s3 d: ρ is resistivity in part a. NYT: "$m = \rho l A = 2700" -> UUSI: "$m = \rho_\text{Al} l A = 2700"
5. tasks.json, fy7-s4 e (new): the spectrum in part a is the slab's, not the plate's. NYT: "vähän levyn spektrin huipun" -> UUSI: "vähän aihion spektrin huipun"
6. solutions.md, fy7-s4 a (new): part d separates surface and inside. NYT: "Aihion lämpötila on" -> UUSI: "Aihion pinnan lämpötila on"

## Checked
Full read (earlier round, hash a870fabdd2784e55): tasks.json (s1–s5), solutions.md, answers.py, figures.py, docs/physics-guardrails.md.

Computed with my own script, from the task data:
- s1: 7,251·10⁵ m/s; 2900 V; 0,2069 T; 7,24 cm; energy ratio 0,9095; directions from v × B.
- s2: 33,3 Hz, 9,90 V; 18,8 km/h; 11,42 km/h; 0,955 N.
- s3: 846 kW, 14,1 %; 27,97 kW; 17,18 kV; 4537 mm², 7,6 cm, 613 t; 0,012 and 8,53 N/m; weight 3,97 N/m.
- s4: 1176 °C; ±36 K; 80,44°, 13,84°; 362 nm; strong at 500 nm.
- s5: six angles agree with the table; 600,3 lines/mm; 589,1 ± 3 nm; He–Na 0,05° and 0,14°.
All word parts judged against their rubrics.

Six figures viewed (unchanged since); force diagram correct. Page layout and other languages not reviewed.

Delta f60eb315eb..HEAD, every changed line:
- s2 c: the limit 11,42 km/h is rounded up to 12 (a minimum goes to the safe side); answer, tolerance (11,4–12,6), criterion, solution and accepted range agree.
- s4 e: λ = 2,0 µm now comes from part a; 362 nm still follows.
- Answer sentences in s1 d, s2 a, s3 a–c, s4 a, s4 c, s5 b: values unchanged.
