VERDICT: PASS
CONTENT-HASH: c087781b5404ae31

## Blocking

## Polish
- assets/sims/fy8/fy8-10/sim.js:88 — the pointer swings toward the heavier (left) pan. A pointer fixed to the beam below the pivot would swing toward the lighter side — draw the tip at `G.cx + 70*s*sin(tilt)`, or point it upward.
- lesson.md:345 — "noin 0,8 % … kuten ytimillä yleensä" holds from carbon upward, not for H-2 (0,12 %) or Li-7 (0,60 %) — say "keskiraskailla ja raskailla ytimillä".

## Checked
- One independent script: He-4 parts 4,032980 u, Δm 0,030377 u (0,759 %), 28,30 MeV, 7,074 MeV/nucleon; 1 u = 931,49 MeV (931,90 with four figures); 1 g gives 8,99·10^13 J; C-12 92,16 MeV, 92,2 MeV → 0,0990 u; 0,0020 u → 1,9 MeV.
- U-238 alpha: 0,004583 u → 4,269 MeV. Po-210 transfer: 5,408 MeV; the mistakes 3734 and −5,408 are right; the alpha share of 5,305 MeV matches the measured 5,30 MeV.
- Every E_B/A model value (H-2 … U-238) and the U and Fe totals agree with my own calculation and with lesson-answers.py.
- Figures to scale: the massat and reaktio bars and their axis breaks are right; the kayra points (seven nuclides sampled) are at the right pixels.
- Q(β∓) with atomic masses is right. The left-out electron binding (U about 0,76 MeV, under 10^-3 of E_B) is stated correctly.
- Carbon burning: 4,38·10^-12 kg, about 10^-10 of the mass. Nuclear ratios are 2·10^5 to 9·10^6 times larger, which matches the model answer.
- Exit ticket: Bi-209 7,85 MeV against Ca-40 8,55 MeV is right.
- Assessment: exactly one correct option everywhere; distractor feedback is right; the Tarkistus-2 curve readings and the fission estimate (about 220 MeV) are right; Etsi virhe gives 8,28·10^18.
- Experiments vary only `ydin`; simState gives dm, EB and EBA. The sim's calc, tilt sign and graph scale implement the lesson's model.
- Scope is inside the FY8 contents. Causality is right (energy released when the nucleus forms; short-range strong force against long-range repulsion), and the lesson agrees with the glossary and the summary.
