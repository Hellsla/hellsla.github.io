VERDICT: PASS
CONTENT-HASH: d783013350327a0b

## Blocking

## Polish
- inquiry.json siirto prompt — "Kuinka paljon lämpöä kuituun syntyy sekunnissa" treats heat as something that forms inside the fibre. The prompt does say that the energy difference stays in the fibre as internal energy, so this is not a wrong picture — could ask "kuinka suuri lämpöteho kuidusta on vähintään siirrettävä pois" or "kuinka paljon kuidun sisäenergia kasvaa sekunnissa".
- inquiry.json ennuste-1, the "tasaantuu" option's feedback — "Ylätilassa on koko ajan vain 55 % atomeista" holds only above the threshold (below it N2 is 33–50 %) — "kynnyksen jälkeen ylätilassa on vain 55 %".
- lesson.md Populaatioinversio — "Lämmittäminen ei tuota sitä" is true in thermal equilibrium with equal degeneracies. This is a fair simplification (C) — no change needed.

## Checked
- One script recomputed every number of lesson-answers.py with my own formulas: rate graph (2,04 / 2,68 / 3,27·10^15 1/s), worked example 3,18·10^15 1/s and 633 nm, CdSe bulk 713 nm, quantum-dot energies, and the koe-1/2/3 model values (threshold 1,22 W; 12,5 / 35 / 80 / 125 / 170 mW; 33,3 / 40,0 / 45,5 %; 66,7 / 83,3 %). All agree.
- siirto: P_lämpö = P_L(λ_L/λ_p − 1) = 96,3 W. The answer 97 W rounds an "at least" value upward, which is right. The tolerance (95,1–98,9) accepts 96 and 96,3. The mistakes 87,9 W and 1096 W are right, and so are the hints and the energies 1,27 / 1,16 eV.
- tarkistus-2: 2,33 eV gives 532 nm. The mistakes 397 nm and 228 nm are right, and the symbolic solution is complete. virhe: 1,3·10^25 against the correct 1,3·10^16 1/s; the 5 MW feedback is right.
- Pysähdy boxes: 1,91 eV gives 1,9 keV; 2,76 eV gives an excess of 1,0 eV, and the dot is smaller than 2,0 nm. The "fotonien määrä puolittuu" answer is right.
- sim.js model matches the rate equations: 3-level n2 = Wτ/(1+Wτ) clamped at 0,55; 2-level n2 = Wτ/(1+2Wτ) < 1/2. inv uses n2 > n1, so P = 1,0 W gives 0. The simState keys n2, inv and Pout are present. The experiments lock levels and mirrors and vary only P.
- Model box and calc box state the steady state, the 10 % loss threshold, that level E3 is empty and that heating is ignored. The numbers are called model values.
- Every prediction, interpret and check item has exactly one correct option. The distractor feedback is right (the inverse-proportionality check 0,86 vs 2,00 eV is right).
- Figures: rate graph pixels on the line to 1 px; the quantum-dot radii are proportional to d as the caption says; the processes and three-level diagrams show the right transitions.
- Facts: ruby lifetime of a few ms (about 3·10^5 × 10^-8 s), He-Ne 633 nm, the 2023 chemistry Nobel (quantum dots), the 2025 physics Nobel (macroscopic tunnelling in circuits), alpha decay as tunnelling.
- Scope: within the FY8 central content (laser and quantum structures). Tunnelling is optional, and the size–colour link stays qualitative.
