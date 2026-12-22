VERDICT: PASS
CONTENT-HASH: 2e76d1a09c304143

## Blocking

## Polish

## Checked
- One script recomputed every number from the task data with my own formulas: He-4 Δm 0,030377 u (0,759 %), 1 u = 931,49 MeV (four-figure constants 931,90 MeV), 1 g ↔ 8,99·10^13 J, C-12 92,16 MeV and 92,2 MeV → 0,0990 u, 0,0020 u → 1,9 MeV; all agree with lesson.md and lesson-answers.py.
- All 32 nuclides: Δm, E_B, E_B/A recomputed; experiment and feedback values (H-2 1,112 … Ni-62 8,795, Fe-56 8,790, U-238 7,570; U-238 E_B 1801,7, Fe-56 492,3 MeV) correct; Ni-62 is the table maximum as stated.
- Figures: kayra point coordinates match E_B/A for every nuclide (scale 1,64 px per A, 24 px per MeV); massat and reaktio bars on their truncated axes match 4,032980 / 4,002603 u and 238,050787 / 238,046204 u, axis starts 3,990 u and 238,040 u as captioned; energia marked not to scale.
- Reaction energies: U-238 alpha 0,004583 u → 4,269 MeV; Po-210 0,005806 u → 5,408 MeV, alpha share 206/210 → 5,31 MeV (measured 5,304 MeV); mistakes 3734 (missing He), −5,408 and 0,005806 are the right wrong values.
- Beta decay atomic-mass bookkeeping (β−: no extra m_e; β+: −2m_e) correct; electron binding energies (≲ 0,8 MeV for U, < 10^-3 of E_B) correctly bounded.
- Etsi virhe: 8,28·10^18 "MeV" from double c², right value 92,16 MeV; 6 H + 6 n = 12,098940 u; exactly one correct option, distractor feedback correct.
- Predictions 1–2, tarkistus-1, tarkistus-2 (240 → 2×120 releases ~200 MeV; 60 → 2×30, 2×120 → 240, 2×60 → 120 all need energy), kertaus (Po-210 → Pb-206, At-210 is β−): one correct option each, feedback physics right.
- Tarkistus-3: 393,5 kJ/c² = 4,38·10^-12 kg, ratio 9,95·10^-11; U-238 alpha 1,9·10^-5, fission 9,1·10^-4.
- Sim: implements Δm = Z m_H + N m_n − m_atom, E_B = Δm·931,5 MeV, E_B/A from AME2020; simState gives dm, EB, EBA for every experiment key (H2, Fe56 … U238); single varied parameter, nothing to lock; exaggerated tilt and model-value status stated.
- Exit ticket Bi-209 7,85 vs Ca-40 8,55 MeV/nucleon; binding-energy direction (released on formation, needed to separate) consistent across theory, misconception, glossary, options and summary.
