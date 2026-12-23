VERDICT: PASS
CONTENT-HASH: 183439e29f909ed2

## Blocking

## Polish
- lesson.md:186 — "fewer and fewer electrons reach the anode" is tied to connecting the voltage, but the number falls as the voltage grows — write "As this voltage is increased, fewer and fewer electrons reach the anode".
- lesson.md, stop task after the new figure — 0.6 eV and 3.6 eV give a ratio of six; "more than five times" is true but less exact — write "six times as large".
- lesson.md, Summary, fourth item — the theory's condition is missing — write "For light of one colour, the intensity determines the number of released electrons; the frequency determines …".

## Checked
- Read in full: lesson text, inquiry.json, exit ticket, lesson-answers.py, the simulation's code, and the diff since the last PASS (new figure `pysaytys` with its lead sentence, `meta.json` prior cards, the work-function wording in the sim's howto).
- Own recomputation of the lesson's numbers: photon energies at 254–650 nm, λ0 = 525.4 nm (Na), 285.7 nm (Zn), 652.6 nm (transfer), worked example 0.702 eV, LED 2.756 eV, wave-model delay 6.9·10³ s, exit ticket 4.1 eV: all agree.
- New figure, rendered: plus terminal (long plate) on the cathode side, minus on the anode side, so the field slows the electrons: right for a retarding voltage.
- Its graph: both curves end at the same −U_s, the bright current is twice the dim one at every U, saturation on the accelerating side; called schematic, and the swapped terminals are said in the alt text.
- The other two theory graphs, rendered: threshold frequencies 5.7 and 10.5·10¹⁴ Hz, parallel lines, energy arrows to scale.
- The four new prior-knowledge cards: c = fλ, kinetic energy, conservation of energy, work |q|U: right and used in the chapter.
- Simulation code: E = hc/λ, E_k,max = E − W, n = 0.4·I, current zero from U_s on; same as the model boxes. Read, not run, in this round (unchanged since the last PASS).
- Experiments: U = 0 locked, only I or λ varies; the measured keys exist.
- Choices: one right option each, the feedback for the wrong ones is right.
- English figure labels and alt text match the Finnish in figures.json. Hash the same at the start and the end.
