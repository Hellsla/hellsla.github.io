VERDICT: PASS
CONTENT-HASH: 74c7f875ccfdb4df

## Blocking

## Polish
- inquiry.json simulaatio.model — the 0,03 eV tolerance also gives an absorbing band just below the ionisation energy of $n_\text{a} = 2$ and $3$, not only the ground state — add "sama koskee muita tiloja".

## Checked
- The change since the last PASS: the visible zone of the strip in sim.js now ends at 750 nm, like `region()`. Lines and ticks use the same linear scale, so every line stays in its right place; my earlier polish item is fixed.
- One script with my own formulas: 3→2 656,47 nm; 486,3/434,2/410,3/397,1/389,0 nm; 2→1 121,6 nm; 5→3 1282 nm; 4→3 1875,6 nm; siirto 1,0402 eV; the wrong calculation 1459 nm. All agree.
- pysähdy boxes: 1,4 eV, 1,28·10^3 nm and −0,54 eV.
- koe-3 in the sim's logic: 10,20 → n = 2, 11,00 passes, 12,10 → n = 3 (within 0,03 eV of 12,089), 14,00 ionises with 0,40 eV.
- Each choice item has exactly one correct option and correct feedback.
- Level and spectrum figures are to scale where they say so (SVG coordinates).
- Bohr's model is presented as a historical step with its limits; schematic radii are stated.
- Energy zero, ground state and the ≥ threshold agree in theory, summary, sim box and exit ticket.
