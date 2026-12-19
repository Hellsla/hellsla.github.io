VERDICT: PASS
CONTENT-HASH: a26eb48f21758c0e

## Blocking

## Polish
- lesson-answers.py:964 — the `fit-H0` comment says "69,7", but the least-squares fit through the origin gives 69,83 (sim-spec.md and the koe-1 solution say 69,8). — Write 69,8.
- lesson.md:552 (summary) and the arrow in figure `alkuaineet` — they leave out the slow neutron capture in giant stars. The body text at line 336 is correct. — Write "muun muassa supernovissa…".
- sim.js:1153 — the whole wave is drawn in the observed Hα colour, though it stretches along the path. Cosmetic only.

## Checked
- The round-1 blocking item is fixed. lesson.md:237 and exit-ticket.json:4 now say "kevyimmistä ytimistä (vedystä litiumiin)", and the exit-ticket time span is fixed.
- I recomputed every number in one script: the hook, the `spektri` figure, the pysähdy boxes, 1/H0 = 1,40·10¹⁰ a, the worked example (70,0), siirto (86,0 Mpc; mistakes 84,3, 86 006 and 6020), tarkistus-2 (72), the virhe item (1,4·10¹³ a), the 1100-fold CMB stretch, helium 25 % and Planck 4,9 / 26,2 / 68,9 %. All agree.
- The sim implements the model: v = 70·d + own motion, z = v/c, λ = λ0(1+z). The readout rounds v to 10 km/s, which gives the values the feedback and solutions quote. The above/below pattern of the galaxies matches the koe-1 solution.
- In the light-wave phase, the local wavelength grows linearly by 1 + 8z. The eightfold exaggeration is stated in the note and in the `model` text, and the speed control changes only the phase.
- koe-1 varies only the galaxy, and simState gives d, dlam, z and v. The slider (40–100) contains 70. The fit's slope is 69,8, a ±7 % tolerance accepts a fit by eye, and the mistakes 50 and 0,0143 are the slider's start value and d/v.
- Exactly one correct option, with correct feedback, in kertaus, ennuste-1, ennuste-2, virhe and tarkistus-1.
- Conditions are stated: v = cz for z < 0,1, 1/H0 as an order of magnitude only, scatter from own motion, no centre, and gravity binding galaxies.
- The CMB decoupling mechanism is right: the photons above 13,6 eV run out and Thomson scattering ends.
- The figures agree with their numbers. The 1280 px and koe-1 390 px captures show the sim working.
