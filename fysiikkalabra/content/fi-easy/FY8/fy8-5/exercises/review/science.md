VERDICT: PASS
CONTENT-HASH: 5ca9206ab9d12208

## Blocking

## Polish
- exercises.json:186 (L2-04) — the key 357.8 nm is an offset chosen to reject 365 nm, not the limit; the check therefore accepts about 350.7–364.9 nm, down to 4 % under the limit of 364.70 nm — a one-sided tolerance in the shared check would be cleaner.

## Checked
- Delta review: L2-04 (answer, answer step, mistake hint, answers.py line), the L1-05 mistake hint and the orbital solution's wording. Unchanged tasks stand on the earlier PASS.
- L2-04 recomputed: 3.40 eV = 5.4468e-19 J, λ = 364.70 nm. "Suurin" is rounded down to 364 nm, because a longer wavelength carries too little energy; the simpler sentences say this correctly. Matches row 17 of the approved list.
- Answer check run with `flJudge` and the step from the shown answer: 364.7, 364.6, 364.5 and 364 accepted; 365 gives "Lähellä"; 91.18 gives its own hint. The shown answer is 364 nm.
- Mistake values: 91.18 nm is hc/13.6 eV (ground state); −2.72 eV is −13.6 eV / 5 (n not squared). Both hints name the right error.
- Orbital wording: the orbital now gives the probability of finding the electron at different places, and there are three 2p orbitals. Both are right and agree with the count of 10 electrons.
- All 19 numeric answers agree with answers.py within tolerance.
- Hash the same at the start and at the end of judging this version.
