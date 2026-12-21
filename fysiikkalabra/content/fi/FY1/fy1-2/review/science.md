VERDICT: PASS
CONTENT-HASH: 9e4118c2f1fd4424

## Blocking

## Polish
- assets/sims/fy1/fy1-2/sim.js:1005 — when the view is at the Sun (reset, d = 0 km) the slider label reads $d = 10^{6{,}00}\,\text{km}$, but the readout under it says $d = 0\,\text{km}$. The slider's lower limit is clamped, so two of its own readings disagree. Not misleading for the experiments (koe-1 starts at n = 7), but the label could show "< 10^6" or hide the exponent when nView < N_MIN.
- exit-ticket.json:2 — $0{,}50\,\text{mm} = 500\,\mu\text{m}$ drops the two significant figures the lesson just taught. $5{,}0\cdot10^{2}\,\mu\text{m}$ keeps them.
- inquiry.json ennuste-1, option "Noin tunti" — "7 AU, vähän vähemmän kuin … Saturnukseen (9,5 AU)": 7 is about a quarter less than 9,5. "selvästi vähemmän" or "Jupiterin ja Saturnuksen välillä" would be more accurate.
- Scope note vs lesson: the scope note gives the heliopause crossing at 119,7 AU (NASA/JPL), while the lesson and sim use 119,0 AU (Burlaga et al. 2019, which is the value that paper gives). The lesson is internally consistent and cites its source; the curriculum note may need updating, not the lesson.

## Checked
- All lesson numbers recomputed in one script with my own formulas: 1 AU light time 499 s = 8,32 min; Neptune 4,50·10⁹ km, 4,17 h; 10⁷/10⁸/10⁹ km → 33,4/334/3340 s and 6,68 AU; siirto 3,236 AU/a; Mercury 3,22 min (mistakes 193 s and 0,0536 h are the right slips); Saturn 79 min; 1 h ≈ 7,2 AU, a week ≈ 1212 AU, 1 ly ≈ 63 200 AU.
- Voyager 2 model d = d₀ + v(t − t₀): 1.1.2026 142,2 AU / 19,7 h (ratio 142); 15.2.2026 142,6 AU vs JPL 143,05 AU from Earth (within the stated ±1 AU); Nov 5 table rows 119,0/131,9/144,9/157,8 AU, 1,78–2,36·10¹⁰ km, 16,5–21,9 h are all right; the ~0,1 km/s gravitational slowing over 2018–2026 is right (GM/r² ≈ 95 m/s).
- Sim scale: Sun 401 px, Earth 3,7 px, Moon 110 px from Earth, Neptune 1,29·10⁶ px; JPL semi-major axes and NASA diameters; ruler 10⁵ km = 28,8 px; scale bar 3,47·10⁵ km; light pulse in simulated time, so pace does not change elapsed time or distance. The model box states the one-line, Sun-referenced and constant-speed limits.
- Experiments: koe-1 varies n with the slider and reads dAU and tLight, which simState gives at exact n. Koe-2 varies pvm and reads vAU and vTh. Each setup isolates its varied parameter.
- Exactly one correct option in each choice item; every distractor is wrong and its feedback gives the correct reason.
- Worked example: symbolic t = s/c, conversions, three significant figures from 30,1 AU, real check.
- Significant-figure rules match the house rules (230 V, exact 10 min, 0,0250 m three, 1,702 → 1,7 m²).
- SI table, prefixes figure, scale table (H atom 0,11 nm, proton 1,7 fm, ly 9,46·10¹⁵ m) are right; the light-year is called a length unit everywhere.
- Dimensional-analysis section: correct, and its limit (numerical factors) is stated.
- Quantity figure is to scale (0–12 cm ticks equal; tip at 0, end at 12,0).
