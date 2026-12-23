VERDICT: PASS
CONTENT-HASH: 06d9580f40051a04

## Blocking

## Polish
- lesson.md:186 — "yhä harvempi elektroni pääsee anodille" is tied to switching the voltage on, but the number falls as the voltage is increased — write "Kun jännitettä kasvatetaan, yhä harvempi elektroni pääsee anodille".
- lesson.md:251 — 0,6 eV and 3,6 eV give a ratio of six; "yli viisinkertaiseksi" is true but less exact — write "kuusinkertaiseksi".
- lesson.md:320 — the summary drops the theory's condition — write "Samanvärisen valon intensiteetti määrää irtoavien elektronien määrän".

## Checked
- Full packet read: lesson, inquiry, lesson-answers.py, exit ticket, sim-spec, sim.js. New since the last PASS: the photocell figure and its lead sentence.
- Photocell circuit in the rendered figure: the source's plus pole is on the cathode's side and the minus pole on the anode's side, so the voltage retards the electrons; light falls on the cathode. The alt text says the same, and that the poles are swapped on the accelerating side.
- I–U sketch: same frequency, two powers; both curves reach zero at the same −U_s, the brighter one saturates at twice the current. Agrees with eU_s = hf − W.
- Other figures as rendered: energy arrows 1,91 / 2,36 / 3,06 eV to scale; lines parallel, thresholds 5,7 and 10,5 · 10¹⁴ Hz, end values 4,3 and 2,3 eV.
- Recomputed with own formulas: E(405) = 3,062 eV, E_k,max 0,702 eV; λ₀ 525,4 (Na), 285,7 (Zn), 652,6 nm (transfer); LED 2,756 eV; delay 6,9 · 10³ s; exit ticket 4,1 eV, 2,10 and 2,64 eV.
- Experiment values: 1,908 eV at 650 nm; 0,025 eV at 520 nm, none at 530 nm; 8 and 16 electrons per second.
- Choices: one right option each, distractor feedback right. Each experiment varies only I or λ.
- Simulation code (read, not run): implements E = hc/λ, E_k,max = E − W and I = I_sat(1 − eU/E_k,max); the even spread of energies is stated in the model box.
- Hash the same at start and end.
