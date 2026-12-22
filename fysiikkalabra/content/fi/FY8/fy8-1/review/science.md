VERDICT: PASS
CONTENT-HASH: cb7e2d4144de9629

## Blocking

## Polish
- lesson.md:186 — "yhä harvempi elektroni pääsee anodille" is tied to switching the voltage on, but the number falls as the voltage is increased — write "Kun jännitettä kasvatetaan, yhä harvempi elektroni pääsee anodille".
- lesson.md:195 — the numbers shown, 0,6 eV and 3,6 eV, give a ratio of six; "yli viisinkertaiseksi" is true but less exact — write "kuusinkertaiseksi".
- lesson.md:264 — the summary drops the condition the theory states ("Samanvärisellä valolla") — write "Samanvärisen valon intensiteetti määrää irtoavien elektronien määrän".
- assets/sims/fy8/fy8-1/sim.js:110 — about 14 % of the electrons drift past the collector and vanish inside the tube even at U = 0, while the reading is the full saturation current — use a smaller launch angle, or keep the electrons between the plates.
- inquiry.json:109 — the model box does not say that the current reading is scaled to the model (20 nA at 100 %, the same at every irrottava aallonpituus) — add one sentence.

## Checked
- All numbers of the theory, worked example, experiments, checks, transfer task and exit ticket recomputed with own formulas: all agree (Na 525,4 nm, Zn 285,7 nm, 405 nm gives 0,702 eV, 450 nm gives 2,756 eV, 1,90 eV gives 652,6 nm, waiting time 6,9·10³ s).
- Numeric mistakes (5,71·10¹⁴, 4,59·10¹⁴, 1,05·10⁻¹⁶, 4,41·10⁻¹⁹) follow from the errors they name.
- Simulation run in Chromium: koe 1 n = 8/16/40 with E_k,max 0,70 eV; koe 2 n = 0; koe 3 1,77/0,74/0,12/0,02 eV, electrons at 525 nm, none at 530 nm.
- Retarding voltage in the same run (405 nm, 50 %): 10,0 nA at 0 V, 5,0 nA at 0,35 V, 0 nA at 0,75 V; U_s = 0,70 V. In a separate copy of the motion code no electron reaches the collector above U_s.
- Each experiment locks the voltage, the metal and the other light parameter, so only the named one varies.
- Choices: exactly one correct each; feedback physics right.
- Graph to scale: thresholds 5,71 and 10,5·10¹⁴ Hz, end values 4,26 and 2,28 eV, slope triangle on the sodium line; energy diagram lengths match 1,91/2,36/3,06 eV.
- Stopping voltage: eU_s = hf − W, slope h/e, zero at f₀; contact potential left out (C).
- Simplifications disclosed: every energetic photon frees an electron, intensity means photon rate, even energy spread.
- Scope and UV-C safety text fit; hash the same at start and end.
