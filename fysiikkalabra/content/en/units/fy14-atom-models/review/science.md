VERDICT: PASS
CONTENT-HASH: 07defef9cd1d0a2a

## Blocking
None.

## Polish
- check-explain, criterion 3: the prompt does not ask how the repulsion depends on the charges, but the criterion grades it. A sentence starter about light nuclei having fewer protons than gold would fix this.
- Bohr idea 3 and the absorb feedback leave out ionisation: a photon above 13.6 eV is also absorbed. No option is above 13.6 eV, so this is C. Adding "(or enough to free the electron)" would complete it.
- `sovella/tasks.json` does not exist. The Apply tasks are in inquiry.json.

## Checked
I reviewed the whole unit again (the earlier hash is not in git history) and also looked at commit 039961877f, which changes only the absorb correct-option feedback. I recomputed every number with one script:
- absorb (the changed text): E2 = −3.40 eV and E1 = −13.6 eV, so E2 − E1 = 10.2 eV. The new feedback gives the same physics and numbers as before; only the display formula became two short sentences. Jumps from n = 1 need 10.2, 12.09 and 12.75 eV, so exactly one option is correct. The 2.0, 11.0 (0.8 eV extra) and 12.5 eV feedback is right.
- Worked example: Ek = 1.328e-12 J (8.29 MeV), kq1q2 = 3.645e-26 J·m, d = 27.4 fm. It is solved symbolically first. The atom is about 5200 times larger than d and about 20 600 times larger than the nucleus.
- closest-approach: Ek = 1.330e-12 J, kq1q2 = 1.822e-26 J·m, d = 13.70 fm. The answer 14 fm is within the 2.5 % tolerance, and the mistake value 27.4 fm is right.
- red-line: 1.889 eV (3.03e-19 J). The mistake values 3.027e-19 and 0.529 are right.
- blue-line: E5 − E2 = 2.856 eV gives 434.2 nm. The mistake values 2279, 365 and 304 nm are right.
- find-error: the student's 821 nm is right for 1.51 eV. The correct 3→1 line is 102.6 nm (12.1 eV).
- check-2: 4→3 is 0.661 eV, 1876 nm. 2→1 is 10.2 eV, 122 nm. 3→2 is 1.89 eV and 4→2 is 2.55 eV.
- review: 410 nm gives 3.02 eV and 656 nm gives 1.89 eV.
- Balmer lines: 656.5, 486.3, 434.2 and 410.3 nm. They agree with Balmer's formula (B = 364.6 nm gives 656.28, 486.13, 434.05 and 410.18 nm). The ionisation wavelength is 91 nm. The electron is about 7290 times lighter than an alpha particle. The atom's diameter (288 000 fm) agrees with the 290 000 fm in foil-read.
- The level figure's values (−13.6, −3.40, −1.51, −0.85 eV; 122 nm UV) are right.
- Each choice has exactly one correct option, and the distractor feedback is right. Theory, summary, checks, model answers and teacher.md agree. Nothing is outside FY14's scope.
