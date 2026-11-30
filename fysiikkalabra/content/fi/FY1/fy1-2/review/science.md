VERDICT: PASS
CONTENT-HASH: fd3f3cb21257f55a

## Blocking

## Polish
- inquiry.json simulaatio.model, voyager-malli; sim.js — the model uses $d_0 = 119{,}0\,\text{AU}$ (Burlaga 2019), but the scope note gives 119,7 AU. The lesson's comparison (142,5 AU against JPL's 143,05 AU from Earth, within 1 AU) is consistent, so this is no error. Tell the teacher, or update the note.
- inquiry.json simulaatio.model — $15{,}341\,\text{km/s}$ is called "ylityksen aikainen arvo", but the brief takes it from JPL's mission status. The difference is under 0,1 km/s; make the attribution match the source.
- lessons/FY1/fy1-2/ — there is no lesson-answers.py, although CLAUDE.md requires one. Every number was correct when recomputed, so this is a process gap only.

## Checked
- I recomputed every number in lesson.md and inquiry.json in one script: 1 AU light time 499 s = 8,32 min; Neptune $4{,}50\cdot10^{9}$ km and 4,17 h; $10^9$ km = 6,68 AU = 3340 s; 33,4/334/3340 s; siirto 3,236 AU/a (mistakes 4,84·10⁸ and 3236); Mercury 3,22 min (193 s, 0,0536 h); Saturn 79 min; 1,702 m²; 7,2 AU/h, 1212 AU/week, 63 000 AU/ly. All are correct.
- Voyager model values: 142,2 AU / 19,7 h on 1.1.2026; 142,5 AU in Feb 2026; table rows 119,0/131,9/144,9/157,8 AU with km and h. All match d = d0 + v(t − t0). Solar slowing 2018–2026 ≈ 0,08 km/s ("noin 0,1" holds).
- Definitions: quantity/unit, the seven SI base quantities, the kg via Planck's constant, prefixes, the light-year as a length, AU and ly as non-SI units defined in metres. Significant-figure rules agree with the guardrails (230 V, exact 10 min).
- Scale table, H atom 0,11 nm and proton 1,7 fm are right. The dimensional-analysis section is correct and states its limit.
- Worked example: symbolic first, 3 s.f. justified, a real reasonableness check.
- Every choice item has exactly one correct option, and each distractor's feedback is right (kertaus, ennuste-1/2, koe-1, voyager-malli, virhe, merkitsevat, checks 1–2).
- koe-1 sets n = 7 with the date locked, and simState tLight/dAU give 33,4 s. koe-2 sets pvm 2026-01-01, and vAU/vTh give 142 AU / 19,7 h (screenshots).
- sim.js implements the stated model: 1 px = 3474 km, Sun 401 px, Earth 3,7 px, Moon 110 px from Earth, Neptune 1,29·10⁶ px. The speed only changes the pace. Sim limits are stated: planets on one line, enlarged probe marker, travel time from the Sun ±8 min.
- The exit ticket is correct (4200 m, 500 µm).
