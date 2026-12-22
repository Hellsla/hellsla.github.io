VERDICT: PASS
CONTENT-HASH: 8acefef32291114f

## Blocking

## Polish
- assets/sims/fy1/fy1-2/sim.js:993/996: the slider is clamped to n = 6. Below $10^{6}\,\text{km}$ (at the Sun after *Alusta*, as in the 1280 px capture) its label says "$d = 10^{6{,}00}\,\text{km}$" while the readout says $d = 0\,\text{km}$. Fix: below N_MIN show the label as "$d < 10^{6}\,\text{km}$". Not misleading for the experiments, which start at n = 7.
- inquiry.json voyager-malli source_note / model: $d_0 = 119{,}0\,\text{AU}$ (Burlaga et al. 2019) differs from the scope note's 119,7 AU (NASA/JPL). The lesson's value is sourced and correct, and the text explains the comparison with JPL's 143,05 AU (a distance from Earth, so agreement to about 1 AU). Ask the teacher to bring the scope note in line; no change to the lesson.
- exit-ticket.json:2: $0{,}50\,\text{mm} = 500\,\mu\text{m}$ makes the trailing zeros look significant, which the lesson itself warns about. $5{,}0\cdot10^{2}\,\mu\text{m}$ would keep two significant figures.

## Checked
- Sim diff since the last pass (4f0a7a31f4, fd549ed2ad) is drawing only (sky parallax, glow, belts, rings, pulse, panel) plus the page-language decimal sign. The physics constants, voyager(), the light-pulse clock (simulated time dt·speed), simState keys and the adapter are unchanged.
- The new Saturn rings are to scale: D-ring inner edge 19,3 px, A-ring outer edge 39,4 px and the Cassini division 33,8–35,2 px all match the real radii (66 900, 136 775 and 117 580–122 170 km) divided by 3474 km. Globe r = 17,35 px.
- One Python script recomputed every number: the Voyager table (2018–2030), 1.1.2026 (142,2 AU, 19,7 h, ratio 142), 15.2.2026 (142,6 AU), 1 AU = 499 s = 8,32 min, 7,2 AU per light-hour, 1212 AU per light-week, 63 241 AU per light-year, $10^{9}\,\text{km}$ = 6,68 AU = 3340 s, koe-1 (33,4/334/3340 s), the worked example (4,503·10⁹ km, 4,17 h), siirto (3,236 AU/a and both mistake values), Merkurius (3,22 min, 193 s, 0,0536 h), Saturnus (79 min, 0,87 min), 1,702 m². All agree.
- Sim scale: the Sun is 401 px, the Earth 3,7 px, the Moon 110,7 px from the Earth, Neptune 1,30·10⁶ px from the Sun, light 86,3 px/s, ruler tick 28,8 px. The claim that the Sun slows the probe by "about 0,1 km/s" over 2018–2026 checks out (energy method: 0,08 km/s).
- koe-1: the slider input → jump → simState n, dAU, tLight give the stated values at n = 7, 8, 9 (capture: 0,0668 AU, 33,4 s). koe-2: vAU and vTh depend only on pvm, so locking nothing is correct.
- Every prediction and check has exactly one correct option, and every distractor's feedback is right. The model's limits are stated: values are model values, not measurements; constant speed; light time counted from the Sun, at most about 8 min different from the time to Earth; the planets are on one line.
- Lesson theory: the SI table, prefixes, significant-figure rules (230 V and 10 min as P7), dimensional check, hydrogen atom 0,11 nm, proton 1,7 fm, light-year 9,46·10¹² km. The worked example is solved symbolically first and has all seven stages.
- The hash was the same at the start and at the end.
