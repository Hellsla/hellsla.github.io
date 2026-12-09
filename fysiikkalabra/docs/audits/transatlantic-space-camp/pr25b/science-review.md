VERDICT: PASS

# Science review, round 2: thermal-insulation simulation (71.1 PR 2.5b)

Scope: simulaatio-block.json, model.js, sim.js (k label, legend), lang en `sims.thermal-insulation`, the four re-made screenshots. I recomputed everything in my own script.

Recomputed:
- C = 838 J/K.
- Foam at 10 mm: kA = 6.60e-4 W/K, Cd = 8.38 J m/K, tau = 1.27e4 s = 212 min, P0 = 1.58 W. All match the calc box.
- Screenshot at 1280 px (trapped air 10 mm, t = 81.5 min): tau = 4.48 h, T = 38.7 °C, P = 0.921 W, Q = 5.26 kJ. All match.
- Screenshot at 360 px (t = 2.19 h): T = 35.7 °C, P = 0.766 W (0.765 by my calculation), Q = 7.77 kJ (7.78). Both differences are rounding of the displayed t.
- Dashed curves at 6 h: foam 20 mm gives 31.3 °C, wool 5 mm 21.4 °C, foam 10 mm 25.4 °C. The curves match.

## Round-1 findings
1. Fixed. Aluminium is removed. The outer air film is now named as slowing real cooling, and both the lead and the model box say to compare shapes and ratios, not times.
2. Fixed. The Moon is at -170 °C. The text says this is an assumption and that in a vacuum heat leaves only by radiation.
3. Fixed in part. The slider stops at 25 mm and the condition "d much smaller than the radius" is stated (see Minor 2).
4. Fixed. A = 0.020 m² (my value is 0.0189 m² for a cylinder with h = 2r).
5. Fixed. The option is called "Trapped air" and the model box says the air cannot circulate.
6. Fixed. "Rate proportional to … (Newton's law of cooling), and its solution is". The value is shown as k = 0.026.
7. Fixed. Units are written (kg·K) and (m·K) throughout.

## Major
None.

## Minor
1. **(B) "The open top, evaporation, the wall of the cup and thermal radiation would speed it up."** In the model the layer covers the whole surface and its outer face is at T_out.
   - The cup wall sits in series with the layer, so it adds resistance and slows the cooling (a ceramic wall adds about 0.13 K/W against 15 K/W for foam 10 mm, so the effect is negligible).
   - Radiation from the outer face belongs to the outer film, so it cannot make real cooling faster than this model.
   - Only losses through uncovered surfaces are faster. The claim is therefore true only if "wall" and "radiation" mean the open top.

   Fix: "The open top would speed it up (evaporation, convection and radiation from the water surface). The film of air outside the layer and the cup's own wall would slow it."
2. **Slider limit.** The model box says "a fair model when d is much smaller than the cup's radius, which is why the slider stops at 25 mm". For 200 mL the radius is about 32 mm, so 25 mm is not much smaller: a cylindrical side shell conducts about 1.36 times more than the flat layer (1.15 at 10 mm). Fix: write "the flat layer is a rough model; at 25 mm it underestimates conduction by about a third", or cap the slider at about 10–15 mm.
3. The canvas shows dry sand as k = 0.200 (`tx(s.k, 3)`), but the stated value is 0.20, so the last digit is spurious. Fix: show each material's value with its own number of figures (0.026, 0.040, 0.033, 0.20).

## Checked and correct
- The energy balance, P = kA(T - T_out)/d, Q = cm(T0 - T), tau = Cd/(kA) and the doubling statement.
- tStop and the stop at 0 °C with its latent-heat reason; the 6 h limit.
- The conductivity values and the note that regolith in vacuum conducts less.
- The legend names each run by material and thickness, and the curves agree with it.
- Every number in the block text is LaTeX with its unit.
