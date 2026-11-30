VERDICT: PASS
CONTENT-HASH: 3bb76ec56defdd8d

## Blocking
None.

## Polish
- check-explain, criterion 3: the prompt does not ask how the repulsion depends on the charges, but the criterion requires it. The physics is right (p–p at 3 fm is about 0.5 MeV, far below 8.3 MeV). A sentence starter such as "Light nuclei have fewer protons than gold, so …" would make the prompt ask what the criterion grades.
- Bohr idea 3 and the absorb feedback leave out ionisation: a photon above 13.6 eV is absorbed. No option is above 13.6 eV, so this is C. "(or enough to free the electron)" would complete it.
- `sovella/tasks.json` does not exist. The Apply tasks live in inquiry.json. This is a pipeline note, not a content fault.

## Checked
One script with CODATA constants:
- Worked example: Ek = 1.328e-12 J (8.29 MeV), d = 27.4 fm, atom/d ≈ 5200, atom/nucleus ≈ 19 700.
- closest-approach: d = k·e·79e/(8.3 MeV) = 13.71 fm. The answer 14 fm is inside the 2.5 % tolerance, and the mistake value 27.4 (charge 2e) is right. The halving holds because the energies are equal. 13.7 fm > 7 fm. Nuclear recoil is 0.5 %, so assuming a fixed nucleus is fair. The units (J·m) are right. The re-flow in commit 2b455e8 kept the same numbers.
- absorb: the jumps from n = 1 are 10.2, 12.09, 12.75, 13.06 … eV, so only 10.2 eV is correct. 2.0, 11.0 and 12.5 eV match no jump, and their feedback numbers are right. The dark-line remark is correct.
- check-explain: the model answer covers the repulsion of two positive nuclei that grows as they approach, uses 27 fm and 8.3 MeV, notes that gold (79 protons) is the extreme case, and says a few fm needs high kinetic energy or another way through. It is sound and agrees with the criteria and teacher.md.
- Lines: 656.4, 486.2, 434.1, 410.2, 121.6 (2→1), 102.6 (3→1), 1875 nm (4→3). The red photon is 1.889 eV. The blue-line mistakes (2279, 365, 304 nm) check, and so do Balmer's formula and the 91 nm ionisation wavelength.
- Every choice item has exactly one correct option, and each distractor's feedback is right. The electron/alpha mass ratio is 7290 ("about 7000").
- Theory, summary, checks and teacher.md agree with each other. FY14 is school-specific and nothing is out of scope.
