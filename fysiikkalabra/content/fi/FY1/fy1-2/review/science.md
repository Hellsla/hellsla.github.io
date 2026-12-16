VERDICT: PASS
CONTENT-HASH: 077526f52b093241

## Blocking

## Polish
- assets/sims/fy1/fy1-2/sim.js:1051–1092 (sky) — the new depth effect makes the stars and dust slide when the view scrolls. At Solar System distances real stars show no visible parallax, so a student could take the slide as a physical effect. The comment says only the ruler and the bodies are true, but students never read it. One clause in the `model` box would fix it ("taustan tähtien liike on vain koriste"), or keep the drift very small.
- inquiry.json simulaatio.model, voyager-malli.source_note; sim.js:12 — 15,341 km/s is called the speed "at the crossing". JPL's mission-status page gives the probe's current heliocentric speed. The difference is about 0,08 km/s, roughly 0,1 AU by 2026, so no number changes. Check the attribution or say "nykyinen nopeus".
- Scope note vs inquiry.json/sim.js — $d_0 = 119{,}0\,\text{AU}$ (Burlaga 2019) instead of the brief's 119,7 AU. The lesson is internally consistent and cites its source. Carried from earlier rounds: tell the teacher or update the scope note.

## Checked
- I recomputed every number in one script (scratchpad re.py) with my own formulas. All of these agree to the shown figures:
  - Voyager model: 142,2 AU and 19,7 h on 2026-01-01; 142,6 AU on 2026-02-15; the table rows 2018/2022/2026/2030 in AU, km and h.
  - Light: one hour of light ≈ 7,2 AU, one week ≈ 1210 AU, one light-year ≈ 63 200 AU; $10^9\,\text{km}$ = 6,68 AU = 3340 s; 33,4 s at $n=7$.
  - Exercises: siirto 3,236 AU/a and its mistakes ($4{,}84\cdot10^8$, 3236); Merkurius 3,22 min (mistakes 193 s, 0,0536 h); 1 AU = 499 s = 8,32 min; Saturnus 79 min and the 0,87 distractor.
- Worked example: $4{,}503\cdot10^9\,\text{km}$, $1{,}502\cdot10^4\,\text{s}$, 4,17 h. It solves symbolically first, rounds to three significant figures from 30,1 AU, and its reasonableness check is a real check.
- Theory: SI table, prefixes, significant-figure rules (0,0250 → 3; 1,702 → 1,7 m²), km² = $10^6$ m², light-year as a length, the dimension argument for $s=ct$, and the Kibble balance and Planck-constant caption are all correct. The scale table magnitudes are right (H atom 0,11 nm, proton 1,7 fm, red cell ~$10^{-5}$ m).
- Predictions: ennuste-1 and ennuste-2 each have exactly one correct option, and every distractor's feedback gives the right physics and numbers. kertaus ($10^{10}$ km), virhe, merkitsevat, check-c2 and tarkistus-1 are also correct.
- Experiments:
  - koe-1: the slider sets $x = 10^n/3474$, so simState dAU and tLight depend only on $n$, and the locked pvm does not affect them.
  - koe-2: vAU and vTh depend only on pvm.
  - Both setups isolate the varied parameter.
- Sim physics: the code diff 6c9e2d0→4f0a7a3 changes only graphics; $d_0$, $v$, $c$, AU, the body data and simState are unchanged.
  - Scale checks: Sun 401 px, Earth 3,7 px, Moon gap 111 px, CPX 86,3 px/s. Saturn's new rings span 1,11–2,27 $R_\text{S}$, which is to scale.
  - Pace changes only the animation rate. The 1280 px capture's readout (145 AU, 20,1 h on 16.12.2026) matches the model.
- Model limits are stated: Sun-based signal time (±~8 min to Earth), the solar slowing of ~0,1 km/s (I recomputed 0,08 km/s), planets drawn on one line, Voyager marker enlarged.
- johtopaatos and tarkistus-3 model answers and the exit ticket (500 µm) agree with the theory.
- The content hash was the same at the start and the end.
