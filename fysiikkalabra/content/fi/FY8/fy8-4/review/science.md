VERDICT: PASS
CONTENT-HASH: b566df0bfe42f8c0

## Blocking

## Polish

## Checked
- Full packet read, except that the drawing part of sim.js was not read line by line. New since the last PASS: the opening picture with its alt text, and one `pending` entry in the simulation.
- Opening picture viewed: the two slits stand one above the other, so the fringes must be horizontal. Picture and alt text ("vaakasuoriksi raidoiksi") now agree with that.
- Simulation change: `pending` lists N, n and osuus while no hit exists (N = 0). It alters no value of the model. The model itself is cos²(πx/s) · sinc²(πx/a), without the first factor for one slit or a measured path, as the text says.
- Experiment numbers replayed with lesson-answers.py: 43 of 1000 for one slit or a measured path, 3 of 1000 for two slits; expected 4,27 % and 0,27 %. The feedback and the model answer use the same values.
- Worked example recomputed: 3,187 · 10⁵ photons per second, spacing 940,8 m, 0,0013 photons in 1,2 m.
- Solar sail 290,5 µN and its two mistakes 145,3 and 9,08 µN; check 2: 794,9 eV and the mistake 5,17 · 10⁵ eV.
- Compton table recomputed: 0,0711, 0,0718, 0,0735, 0,0752, 0,0760 nm.
- Figures viewed: one-slit, two-slit and measured-path distributions have equal areas, x₀ is on the first dark fringe; in the Compton picture p = p′ + p_e as vectors and the scattered wave is longer.
- One right option in each choice; each experiment varies only the slits or the path measurement.
- Hash the same at start and end.
