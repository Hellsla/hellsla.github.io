VERDICT: PASS
CONTENT-HASH: a870fabdd2784e55

## Blocking
None.

## Polish
1. solutions.md, fy7-s1 d (Järkevyys): the task gives no slit size. NYT: "Ero on paljon raon kokoa suurempi, joten magneetti erottaa isotoopit varmasti." -> UUSI: "Magneetti erottaa isotoopit, kun rako on selvästi tätä eroa kapeampi."
2. solutions.md, fy7-s5 d: the second order of 589 nm exists only below about 850 lines/mm. NYT: "Siksi tarvitaan lisäksi tiheämpi hila, jossa kulmat ovat suurempia, tai tarkempi goniometri." -> UUSI: "Siksi tarvitaan lisäksi tarkempi goniometri tai tiheämpi hila, jossa kulmat ovat suurempia (toinen kertaluku näkyy vain, kun viivoja on alle noin $850$ millimetrillä)."
3. solutions.md, fy7-s5 d: averaging the two sides removes the tilt error only to first order. NYT: "mikä poistaa hilan kallistuksen aiheuttaman virheen" -> UUSI: "mikä pienentää hilan kallistuksen aiheuttamaa virhettä"
4. solutions.md, fy7-s3 d: ρ is resistivity in part a and density here; part e already writes ρ_Al. NYT: "$m = \rho l A = 2700" -> UUSI: "$m = \rho_\text{Al} l A = 2700"

## Checked
Read in full: tasks.json (s1–s5, every part and criterion), solutions.md (every part, Hyväksytään myös, Yleisiä virheitä), answers.py, figures.py, docs/physics-guardrails.md. Old review reports were not opened.

Computed with my own script, from the task data:
- s1: 7,251·10⁵ m/s; 1,450·10⁵ V/m, 2900 V; 0,2069 T; r₁₀ 0,3638 m, Δx 7,24 cm; v₁₀ 7,60·10⁵ m/s; mass ratio 0,9095, 27,3 kV. Force directions and plate polarity from v × B.
- s2: 33,3 Hz, 9,90 V; 5,236 m/s, 18,8 km/h; 3,17 m/s, 11,4 km/h; 0,955 N; 1 % slope 8,8 N.
- s3: 9,40 Ω; 846 kW, 14,1 %; 27,97 kW, 0,47 %; 17,18 kV; 0,51 kV; 4537 mm², 7,6 cm, 20 t and 613 t; 0,012 and 8,53 N/m; weight 3,97 N/m.
- s4: 1449 K, 1176 °C; ±36 K; 80,44°, 9,56°, 13,84°; 362 nm; strong at 500 nm, weak at 667 and 400 nm.
- s5: all six angles from 600 lines/mm agree with the table to 0,1°; fit 600,3 lines/mm; 589,1 nm; 586,4–591,8 nm; He and Na angles 20,64° and 20,70°, 44,84° and 44,97°; ±1 nm in order 2.
Word parts s1a, s1e, s2d, s3d, s4b, s4d, s5d, s5e judged against their rubrics.

Figures s1-implanter, s1-forces, s2-signal, s4-spectrum, s4-fibre and s5-graph viewed as rendered SVG and against the data. The force diagram has the right object, directions and equal lengths, with velocity drawn apart. The full page layout and other languages were not reviewed.
