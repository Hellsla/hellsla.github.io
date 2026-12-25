VERDICT: FAIL
CONTENT-HASH: 479a63751ebfcfc4

## Blocking
- inquiry.json:122 (pred-3, feedback of "Kaarevalla radalla") — **B**: "Pidempi rinne on myös loivempi, joten kiihtyvyys on pienempi" holds only on average. The simulation's curved track starts at 58° from 10 m and stays steeper than the 45° track down to 6.2 m, so the acceleration is at first larger there, and the picture shows it. — Write "keskimäärin loivempi, joten kiihtyvyys on keskimäärin pienempi". Likewise line 118: "Jyrkkä rinne kiihdyttää keskimäärin enemmän mutta lyhyemmän matkan".
- inquiry.json:331 (johtopaatos, 4th criterion) — **A** (assessment): the criterion requires that the lost mechanical energy became internal energy, but the prompt (line 326) asks only when the energy is conserved, how much it decreases and why the mass does not matter. — Add the question to the prompt ("Mihin mekaaninen energia silloin muuttuu?") or remove the criterion.

## Polish
- lesson.md:85 — "Vaunun nopeus … riippuu silloin vain siitä, kuinka paljon alemmas se on … laskeutunut" needs a start from rest; the context only implies it — "Levosta lähteneen vaunun nopeus …".
- lesson-answers.py:889–897 — RK4 steps straight across the bends of the straight track (h2 8.3684 m, v 14.0099 m/s), while sim.js now splits the step exactly (8.3701 m, 14.0071 m/s); no published number changes — use the same splitting.

## Checked
- All numbers of the worked example, the cart, virhe, siirto and check-2, with their mistake values, recomputed with own formulas: they agree.
- Experiment values from an independent energy balance: v 14.007 m/s; 100 N: −4.737 kJ; 200 N: s 45.94 m, h2 7.659 m, −9.188 kJ.
- Simulation run in the browser with nine settings (both tracks, F 0–300 N, h1 5–20 m, m 400–800 kg): v_pohja, h2, s and ΔE_mek = W agree with theory; straight track exact.
- sim.js: Newton's second law along the track, energies from the state, W from −F s; bars to one scale.
- Experiments 1–3 lock everything but the varied parameter; the measured keys exist in simState.
- Derivation of the work–energy relation, signs of work, displacement against distance, and the two meanings of W: correct, conditions stated.
- Figures: laakso (car 2 at h/2, speed arrows 1 : √2, equal bar sums), tyo (directions), palkit (160 − 64 = 96): correct.
- Every choice has exactly one correct option; exit ticket and check-3 criteria agree with the theory.
- Scope within FY4; hash the same at start and end.
