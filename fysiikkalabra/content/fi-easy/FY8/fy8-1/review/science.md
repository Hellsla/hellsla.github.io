VERDICT: PASS
CONTENT-HASH: f2ebc501cb688934

## Blocking

## Polish
- assets/sims/fy8/fy8-1/sim.js:1043 — the lamp shines through the glass tube down to 200 nm; glass absorbs UV-C — the `model` box could say the tube has a quartz window.
- inquiry.json simulaatio.model — "Mallin tulokset vastaavat sitä, mitä … kokeissa mitattiin" holds for the threshold, intensity and slope, not the counts — add "laadullisesti".
- inquiry.json virhe, last feedback — visible photons are about $2{,}8$–$5{,}2 \cdot 10^{-19}$ J, not "noin 3–5" — match tarkistus-2's 1,8–3,1 eV.
- lesson.md "Fotoni: valon energiakvantti" — "Jos $hf > W$, elektroni irtoaa" omits the equal case the summary states as $hf \geq W$ — write ≥ (C as it stands).

## Checked
- One script recomputed every number with my own formulas: pysähdys (6,9e3 s ≈ 1,9 h), eV conversion, 500 nm (3,97e-19 J, 2,48 eV), 1240 eV nm, λ0 Na 543,9 nm and Zn 287,7 nm, f0, worked example 0,782 eV, koe-3 (540 nm 0,016 eV, 545 nm none, 544 nm, f0 mistake), johtopäätös (2,48→3,10 eV, 0,20→0,82 eV), siirto 652,6 nm and both mistakes, tarkistus-2 2,756 eV, exit ticket (4,1 eV; 2,10 and 2,64 eV): all agree.
- Graph "kuvaaja" measured in SVG units: Na f0 5,51e14, 4,34 eV at 16e14, Zn parallel from 10,4e14, slope triangle on the line equals h; to scale.
- Figure "energia": arrows 1,91 / 2,28 / 3,06 eV to scale against W.
- Worked example: symbolic first, conversions, rounding reason, real check.
- Conditions stated: one photon per electron, "tavallisessa valossa", why E_k,max is a maximum, the model's every-photon emission, intensity as photon count.
- Each prediction has exactly one correct option; distractor feedbacks are right and use the sim's values (8 → 16 per s, 0,78 eV).
- Experiments: initial values on the slider grid, the locked parameters isolate the varied one, simState gives E, Ek, n.
- sim.js: E = hc/λ, emission when E ≥ W, Ek = E − W, n = 0,4·I; speed affects only the animation; the panel is to scale.
- Scope inside FY8 and the slot (no de Broglie); UV-C safety and the zinc threshold (365 nm insufficient) correct.
