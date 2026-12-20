VERDICT: PASS
CONTENT-HASH: 12527761046b82f2

## Blocking

## Polish
- inquiry.json:508 (simulaatio.model) — the box says the 0,03 eV tolerance turns a slider band into absorption only for the ground state (13,20–13,55 eV). The same happens from $n_\text{a} = 2$ (every value 3,00–3,35 eV) and from $n_\text{a} = 3$ (1,25–1,50 eV). Not wrong, because the sentence names the ground state. — Optional fix: "esimerkiksi perustilasta …", or add a note that the same holds just below the ionisation energy of every state.
- sim.js:1007 — `region()` calls 700–750 nm "näkyvä", but the visible zone of the strip ends at 700 nm, so an absorption photon of 1,65–1,77 eV gets a region name but no triangle. No emission line falls there. — Optional: let the zone and the region use the same limit.

## Checked
- One script recomputes all numbers in lesson-answers.py from my own formulas, and each one matches. Worked example $3 \to 2$: 1,8889 eV, 3,0260·10⁻¹⁹ J, 656,47 nm. Balmer 486,3/434,2/410,3/397,1/389,0 nm. Series limits 91,2/364,7/820,6 nm. Paschen $4 \to 3$ 1875,6 nm. Visible-light energies 1,77–3,26 eV.
- Numeric tasks: siirto $hf = 1{,}8902$ eV, $E_\text{k} = 1{,}0402$ eV. Its mistakes 1,89 and 2,74 eV match. tarkistus-2 gives 1282,2 nm, and its mistakes give 2279 and 820,6 nm. Exit ticket 12,09 eV. Pysähdy answers 1,4 eV and 1,28·10³ nm. Kertaus 1,89 and 3,02 eV.
- Ennuste 1–3: in each, exactly one option is right. The feedback numbers match the model (the differences between lines are 170, 52 and 24 nm). Each distractor's feedback names the misconception correctly.
- Etsi virhe and tarkistus-1: exactly one option is right in each, and each distractor's feedback is correct physics.
- Sim model: I ran the `model()` logic in Python. The koe-3 values give 10,20 → $n = 2$, 11,00 → passes, 12,10 → $n = 3$ (within 0,03 eV of 12,089) and 14,00 → ionised with $E_\text{k} = 0{,}40$ eV. The model box's claim for 13,20–13,55 eV is true.
- Experiments: koe-1/2 lock `mode` and `na` and vary `ny`. koe-3 locks `mode` and `na` and varies `Ef`, and the slider step reaches all four values. simState gives `dE`, `lambda`, `nEnd` and `Ek` at those settings.
- Sim drawing: the spectrum zones cover every possible emission line (UV 91–122, visible 410–656, IR 1094–1876 nm). Bohr radii are schematic, and both the sim's note and the model box say so. The level diagram is to scale above $n = 2$.
- Figures: in `levels`, the levels from $n = 2$ to 6 are to scale (I checked the pixels). `spectrum` is to scale at 1,23 px/nm, with every line and the 365 nm limit in place. The absorption picture is about 9,2 px/eV throughout. The Bohr picture's radii are 1 : 4 : 9 as stated.
- Scope: $E_n$ is given as data and not derived. Bohr's model is handled qualitatively as a historical step, and its limits are stated (one-electron atoms, line intensities, no real orbit). Ionisation from $n = 4$ by a 656 nm photon is correct continuum absorption.
- Consistency: the energy zero, the ground state, the ionisation energy and the "≥" threshold for ionisation are stated the same way across the theory, summary, glossary, sim box, exit ticket and model answers.
