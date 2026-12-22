VERDICT: FAIL
CONTENT-HASH: 9753301ed72aa4f9

## Blocking
- solutions.md:520 (L1-11, reasonableness) — **A**: not fixed since my previous report. "That is why the momentum of light shows only in single events such as the Compton effect" is false and contradicts the lesson (light pushes every surface it strikes, F = P/c) and L1-08 (the push on a mirror can be measured). One photon's momentum is tiny, but the push of very many photons is measurable. — Fix: "That is why the momentum of one photon goes unnoticed in everyday life. The push of light shows only with very many photons and a sensitive measurement."

## Polish
- exercises.json (L1-10) — the task asks for the rest energy in megaelectronvolts from the MAFY table, but the table lists the rest mass as 0.511 MeV/c²; the solution explains the link, the task does not — name the row: "rest mass, given in the unit MeV/c²".

## Checked
- Delta review: the only change is the text of L1-10; the blocking sentence was outside the diff, so I read it on disk.
- L1-10, new text: "the mass of the electron corresponds to the energy m_e c², the rest energy" is right and says what the named later chapter says; its title is given correctly.
- L1-10: E = hc/λ = 17.44 keV; 17.44/511 = 3.413 % (3.41 ✓). The solution uses the same rest energy, 0.511 MeV.
- L1-10 scope: mass–energy equivalence is FY8 content, and the task now gives what it needs.
- All 21 numeric answers recomputed with my own formulas beside answers.py and the stored answers: all agree within tolerance.
- L1-11: h/550 nm = 1.2 · 10^-27 kg·m/s; the ratio to the mosquito, 6 · 10^-22, is right. Only the conclusion is wrong.
- Hash the same at the start and the end.
