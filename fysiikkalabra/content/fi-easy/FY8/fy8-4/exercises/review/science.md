VERDICT: FAIL
CONTENT-HASH: b2d81246396328cb

## Blocking
- solutions.md:486 (L1-11, reasonableness) — **A**: not fixed since my previous report. "Siksi valon liikemäärä huomataan vasta yksittäisissä ilmiöissä, kuten Comptonin ilmiössä" is false and contradicts the lesson (light pushes every surface it strikes, F = P/c) and L1-08 (the push on a mirror can be measured). One photon's momentum is tiny, but the push of very many photons is measurable. — Fix: "Siksi yhden fotonin liikemäärää ei huomaa arjessa. Valon työntö näkyy vasta, kun fotoneja on hyvin paljon ja mittaus on herkkä."

## Polish
- exercises.json (L1-10) — the task asks for the rest energy in megaelectronvolts from the MAFY table, but the table lists the rest mass as 0.511 MeV/c²; the solution explains the link, the task does not — nimeä taulukon rivi: "lepomassa yksikössä MeV/c²".
- solutions.md:384 (L1-10) — "Massa ja energia ovat sama asia eri muodossa" is looser than the Finnish source and the new task text — write "Elektronin massaa vastaa energia m_e c²".

## Checked
- Delta review: the only change is the text of L1-10; the blocking sentence was outside the diff, so I read it on disk.
- L1-10, new text: "the mass of the electron corresponds to the energy m_e c², the rest energy" is right and says what the named later chapter says; its title is given correctly.
- L1-10: E = hc/λ = 17.44 keV; 17.44/511 = 3.413 % (3.41 ✓). The solution uses the same rest energy, 0.511 MeV.
- L1-10 scope: mass–energy equivalence is FY8 content, and the task now gives what it needs.
- All 21 numeric answers recomputed with my own formulas beside answers.py and the stored answers: all agree within tolerance.
- L1-11: h/550 nm = 1.2 · 10^-27 kg·m/s; the ratio to the mosquito, 6 · 10^-22, is right. Only the conclusion is wrong.
- Hash the same at the start and the end.
