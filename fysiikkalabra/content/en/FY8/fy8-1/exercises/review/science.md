VERDICT: FAIL
CONTENT-HASH: 89085ec86d828a81

## Blocking
- exercises/solutions.md:402 (L3-03, Reasonableness) — A: "W = h f_0 ≈ 2.3 eV, so the metal may be sodium". The data give 2.29 eV and 540 nm. In this set potassium is now 2.29 eV (541 nm) and sodium 2.36 eV (525 nm), so the task points to the wrong metal — write "$W = h f_0 \approx 2.29\,\text{eV}$, so the metal may be potassium".

## Polish
- exercises/solutions.md:564 (L2-10) — the simulation's 2.3 eV (539 nm) stands beside the theory's 525 nm with no reason for the gap — add "the theory uses the table value 2.36 eV".

## Checked
- Recomputed in one script: L1-05 0.66 eV; L1-07 5.537e14 Hz and 541.5 nm; L2-03 1.926 eV; L2-04 2.363 eV; L3-01 6.450e5 m/s (E_k 1.895e-19 J = 1.18 eV, 0.2 % of c); L3-02 437.6 d → 440 d; L3-05 1.810 µA, U_s 1.107 V. All agree with exercises.json, solutions.md and answers.py.
- New work functions Na 2.36, K 2.29, Zn 4.34 and Mg 3.66 eV are used in every task that gives a value for these metals; no old value (2.28, 2.30 for potassium, 4.31, 3.68) is left.
- Order of the metals: K is now below Na, and L1-07 says so with the longer threshold wavelength (541 > 525 nm). Caesium comparison (2.14 < 2.36 eV, 579 > 525 nm) holds.
- L1-08: 3.40 eV > 2.36 eV > 1.91 eV, so the explanation holds. L3-02: blue light at 2.7 eV still exceeds 2.36 eV.
- L2-10 is an external PhET task: its 2.3 eV for sodium and 4.3 eV for zinc are described as the simulation's own model. The answer is unchanged.
- Unnamed metals (graph A 2.30 eV, L3-04 2.30 eV) are not affected.
- Visible range 1.7–3.3 eV: 750–380 nm give 1.65–3.26 eV.
- figures.json: 525 nm, 0.70 eV, f0 5.7e14 and 10.5e14 Hz, and 4.3 eV at 16e14 Hz recomputed.
- Hash the same at start and end.
