VERDICT: FAIL

# Science review: thermal-insulation simulation (71.1 PR 2.5b)

Scope: simulaatio-block.json (lead, howto, model, calc), model.js, sim.js, lang en `sims.thermal-insulation`, screenshot sim-running-1280.png. Recomputed in my own script: C = 838 J/K; foam 10 mm: kA = 1.32e-3 W/K, Cd = 8.38 J m/K, tau = 6348 s = 106 min, P0 = 3.17 W (all match calc box). Screenshot readout (still air, 10 mm, t = 80 min): tau = 2.24 h, T = 34.2 °C, P = 1.38 W, Q = 9.03 kJ (all match). Code formulas match the stated model; tStop is correct.

## Major

1. **(A) "Real curves are lower than the curves here" is wrong in a large part of the parameter space, and aluminium shows a wrong picture.** The model fixes the outer face at T_out, i.e. it treats the outside convection/radiation film as a zero resistance. That film is in *series* with the layer, so leaving it out makes the model cool *faster*, not slower. Aluminium gives tau = 0.09 s (1 mm) to 4.4 s (50 mm): the water jumps to T_out at once, which suggests that foil makes a cup cool instantly and contradicts the lesson's own cup experiment with foil (bare cup tau about 24 min). With an outer film h of about 10 W/(m² K) (P = (T - T_out)/(d/(kA) + 1/(hA))), aluminium gives about 35 min, sand 1 mm 37 min instead of 1.8 min, foam 10 mm 141 min instead of 106 min. Only the open top/evaporation (parallel losses) make real cooling faster.
   Fix (preferred): add the surface film in series, tau = C(d/(kA) + 1/(hA)), state h and its source in the model box; then aluminium behaves like a bare cup, which also lets the page's Figure 5 be compared. Minimum fix: remove aluminium from the menu and rewrite the sentence: the layer's outer face is assumed to be at T_out; the real outer surface adds resistance (slower cooling), the open top and evaporation add losses (faster cooling).

2. **(A/B) "Lunar night" is set to -100 °C, and a fixed outer-face temperature is not the model for vacuum.** The equatorial lunar night surface is about -170 to -180 °C (about 95-100 K). In vacuum there is no surrounding medium to hold the outer face at a temperature: heat leaves the outer face only by thermal radiation, which is the bottleneck. Fix: use about -170 °C (update `SURROUNDINGS.moon` and `YAXIS.moon`) and say in the model box that on the Moon the outer face is assumed to be held at this temperature (e.g. in contact with cold regolith), which in reality would be set by radiation; or drop the option.

## Minor

3. **(B) Flat-layer approximation not bounded.** For d up to 50 mm on a cup of radius about 35 mm, a cylindrical shell conducts about 1.6 times more than the flat layer of the inner area. Fix: add "valid when d is much smaller than the radius of the cup" to the model box, or cap the slider at about 20 mm.
4. **Area 0.040 m² is about twice the surface of 200 mL of water** (cylinder with h = 2r: 0.019 m²). It scales every tau by about 2. Fix: use 0.020-0.025 m², or state the cup's dimensions that give 0.040 m².
5. **(B) Still air at 10-50 mm** has k = 0.026 W/(m K) only if convection in the gap is suppressed. Fix: name the option "still air (trapped)" or add one clause in the model box.
6. **Calc box:** "This gives Newton's law of cooling:" is followed by its solution. Fix: "The rate of cooling is proportional to T - T_out (Newton's law of cooling); its solution is". The canvas shows k = 0.0260 for a value given as 0.026 (spurious figure); show 0.026.
7. Unit formatting differs between boxes ((kg·K) vs (kg K)); harmonise.

## Checked and correct
Q = cm(T0 - T), the energy balance, tau = Cd/(kA), the doubling statement, the stop at 0 °C and its reason (latent heat), the conductivity values and their sources, wool felt above still air, the freezer value, the arrow width growing with P, every LaTeX number with its unit in the block text.
