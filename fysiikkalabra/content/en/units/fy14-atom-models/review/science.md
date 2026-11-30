VERDICT: PASS
CONTENT-HASH: 54c5b207579f04c8

## Blocking
None.

## Polish
- check-explain, criterion 3: the prompt does not ask how the repulsion depends on the charges, but the criterion grades it. A sentence starter about light nuclei having fewer protons than gold would fix this.
- Bohr idea 3 and the absorb feedback leave out ionisation: a photon above 13.6 eV is also absorbed. No option is above 13.6 eV, so this is C. Adding "(or enough to free the electron)" would complete it.
- `sovella/tasks.json` does not exist. The Apply tasks are in inquiry.json.

## Checked
The diff, then everything again, with one script:
- closest-approach (the changed Substitution step). The new text names k, q1 and q2 and gives kq1q2 = 1.823e-26 J·m. Then it writes d = kq1q2/Ek = 1.823e-26 J·m divided by 1.330e-12 J = 1.37e-14 m. My values: Ek = 1.3297e-12 J, kq1q2 = 1.8223e-26 J·m, d = 13.70 fm. The numbers are the same as before and the units are right (N·m²/C² · C² = J·m). The answer 14 fm is within the 2.5 % tolerance, and the mistake value 27.4 fm (charge 2e) is right. The step still solves symbolically first.
- Worked example: Ek = 1.328e-12 J (8.29 MeV), kq1q2 = 3.645e-26 J·m, d = 27.4 fm. The atom is about 5200 times larger than d and about 20 600 times larger than the nucleus.
- red-line: 1.889 eV (3.03e-19 J). The mistake values 3.027e-19 and 0.529 are right.
- blue-line: E5 − E2 = 2.856 eV gives 434.2 nm. The mistake values 2279, 365 and 304 (as a magnitude) are right.
- absorb: jumps from n = 1 need 10.2, 12.09 and 12.75 eV, so exactly one option is correct.
- find-error: the student's 821 nm is right for 1.51 eV; the correct 3→1 line is 102.6 nm.
- check-2: 4→3 is 0.661 eV, 1876 nm. 2→1 is 122 nm.
- Balmer lines: 656.5, 486.3, 434.2 and 410.3 nm, which agree with Balmer's formula (B = 364.6 nm). The ionisation wavelength is 91 nm. The electron is about 7290 times lighter than an alpha particle. The atom's diameter (2 · 144 pm = 288 000 fm) agrees with the 290 000 fm in foil-read.
- Every choice has exactly one correct option, and the distractor feedback is right. Theory, summary, checks and teacher.md agree. Nothing is out of FY14's scope.
