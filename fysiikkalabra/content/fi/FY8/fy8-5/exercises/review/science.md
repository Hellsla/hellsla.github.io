VERDICT: PASS
CONTENT-HASH: ca7a956f0738a4f0

## Blocking

## Polish
- exercises.json:186 (L2-04) — the key 357.8 nm is an offset chosen to reject 365 nm, not the limit; the check therefore accepts about 350.7–364.9 nm, down to 4 % under the limit of 364.70 nm — a one-sided tolerance in the shared check would be cleaner.

## Checked
- Delta review: L2-04 (answer, answer step, mistake hint, answers.py line), the L1-05 mistake hint and two wording fixes in solutions.md. Unchanged tasks stand on the earlier PASS.
- L2-04 recomputed: 13.6 eV / 4 = 3.40 eV = 5.4468e-19 J; λ = hc/E = 364.70 nm. A longer wavelength carries too little energy, so "suurin" is rounded down to 364 nm. The solution says so; it matches row 17 of the approved list.
- Answer check run with `flJudge` and the step from the shown answer: 364.7, 364.6, 364.5 and 364 accepted; 365 gives "Lähellä"; 91.18 gives its own hint. The shown answer is 364 nm.
- Mistake values: 91.18 nm is the ground-state limit hc/13.6 eV; −2.72 eV is −13.6 eV / 5 (n not squared). Both hints name the right error.
- Wording fixes: string modes 40, 80 and 120 Hz follow the number of antinodes; three 2p orbitals. Both right.
- All 19 numeric answers agree with answers.py within tolerance.
- Hash the same at the start of the judged version and at the end. The set was edited during my first reading, so I made the packet again and judged the new version.
