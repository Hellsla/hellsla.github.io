VERDICT: PASS
CONTENT-HASH: 7084ccb626c436ab

## Blocking

## Polish
- assets/sims/fy8/fy8-10/sim.js:1098 — the pointer hangs below the pivot but swings towards the lower (heavier) pan (`G.cx - 70*s*sin(tilt)`); a pointer rigid with the beam would swing the other way (`+`), or should point upwards from the beam. It is only the picture; Δm and the readout are right.
- lesson.md:350 (pysahdy 1800/1805 MeV) and lesson.md:347 — "Q = sum of binding energies after − before" holds when the numbers of protons and of neutrons are each unchanged; "nukleoneja on yhtä monta" states only A. True for fission and fusion of nuclei as taught, so C-level; "protoneja ja neutroneja on kumpiakin yhtä monta" would make it exact.
- lesson.md:229 — "enintään satoja kiloelektronivoltteja": the total electron binding energy of uranium is about 0,76 MeV; the claim holds (still "hundreds of keV", and the ratio 4·10⁻⁴ is under one thousandth as said).

## Checked
- One script recomputed Δm, E_B and E_B/A for H-2, He-4, Li-7, C-12, O-16, Ca-40, Si-28, Fe-56, Ni-62, Ag-107, Sn-120, Pb-208, Bi-209, U-235/238 from the AME2020 masses (spot-checked against AME2020): all lesson, feedback, model-answer and figure numbers agree (He-4 7,074; Ni-62 8,795 > Fe-56 8,790; U-238 1801,7 MeV / 7,570).
- 1 u = 931,49 MeV with six-figure constants, 931,90 with four; 1 g → 8,99·10¹³ J; C-12 pause 0,0990 u; 0,0020 u → 1,9 MeV.
- U-238 α: 0,004583 u, Q = 4,269 MeV; Po-210 transfer 0,005806 u, Q = 5,408 MeV, mistakes 3734 / −5,408 / 0,005806, alpha share 5,305 MeV (measured 5,304).
- Figures: kayra points (x = 130+1,64A, y = 300−24·E_B/A) on the computed values; massat and reaktio bars on their truncated scales.
- Etsi virhe: 92,16 MeV vs 8,28·10¹⁸; exactly one correct option, distractor feedback right.
- Tarkista 2: fission 240→2×120 ≈ +216 MeV; the three distractors need energy; feedback values read correctly from the curve.
- Tarkista 3: 4,38·10⁻¹² kg, relative 9,95·10⁻¹¹; U-238 α 1,9·10⁻⁵, U-235 fission 9,1·10⁻⁴.
- Exit ticket 7,85 vs 8,55 MeV; deuterium 2,224 MeV; mass-defect percentages 0,76 / 0,81 %.
- β⁻ and β⁺ atomic-mass Q formulas (2m_e) correct; atomic-mass electron cancellation stated where used.
- sim.js implements Δm = Z m_H + N m_n − m_atom, E_B = Δm·931,5 MeV; simState gives dm, EB, EBA; experiment initial values and all `values` keys exist in NUC; tilt towards the separate nucleons; limits stated in `model`.
