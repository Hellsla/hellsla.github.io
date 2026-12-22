VERDICT: PASS
CONTENT-HASH: df79d17ea99a2f59
## Blocking
- none
## Polish
- lesson.md:360 (figure `sovitus`, aria-label) — says the points run "from zero to four seconds at tenth-of-a-second intervals", but the drawn axis, with ticks at 1.2/2.4/3.6 s, reaches 4.8 s and the 41 points are 0.12 s apart (the curve and the 3T = 3.6 s arrow are right) — change the label to "from zero to about five seconds" and drop "tenth-of-a-second", or regenerate the points at 0.1 s.
- inquiry.json `simulaatio` howto ("the weight moves as in the measurement") — the playback weight follows the noise-free A_d sin(2πt/T_d), not the noisy points (the readout shows the nearest point separately). This is harmless, but "moves as the oscillation the data were simulated from" would be exact.
## Checked
- Definitions: periodic motion, oscillation, equilibrium position, signed displacement, amplitude (not 2A), period (same place *and* same direction), f = 1/T, Hz. These match the glossary and fy5 circular-motion terms. The carousel counter-example is right.
- Conditions stated: undamped, sine only for spring weight / small-angle pendulum, timing from the upward pass through equilibrium (C = 0), radian mode.
- Recomputed in one script (sim's Park–Miller data): koe-1 d = 1.85/0.13/3.70 cm for A = 3/6/12. koe-2 N = 6, 3 and f = 1.25, 0.625 Hz. koe-3 grid best A = 8.5 cm, T = 2.20 s, d = 0.13 cm (2.15 s and 2.25 s give 0.89 and 0.84), f = 0.455 Hz. Set 1 peak-to-peak 12.4 cm. Sim load d = 3.92 cm, which matches the 1280 px capture.
- Worked example: T = 0.60 s, x = 2.0 cm. Degree-mode 0.18 cm. The reasonableness check (T/4 = 0.15 s, T/2 = 0.30 s) is a real check.
- siirto 3.804 cm. The mistakes 0.0877 (degrees), −3.80 (f taken as T) and 8.0 (2A) are correct.
- virhe f = 1.11 Hz; tarkistus-2 f = 3/5.4 = 0.556 Hz, mistakes 1.8, 1.11, 0.185 are right, and a 0.81 m pendulum fits T = 1.8 s. tarkistus-3 T = 0.800 s, f = 1.25 Hz, range 0.378–0.482 m, C ≈ 0 means the weight moves away from the sensor.
- Every choice item (kertaus, ennuste-1/2, virhe, vaihe, tarkistus-1) has exactly one correct option, and every distractor's feedback is right. With C = π/2 the extreme position at release is correct.
- Experiments: koe-1 locks set and T = 1.6 s, varies A. koe-2 locks A = 6 cm, varies T. simState has d, N, f, A at those values.
- Figures to scale: `kuvaaja` (A = 4 cm, T = 0.8 s, arrows 0.2→1.0 s and 0.8→1.6 s). In `osat` the A arrows equal the animated extreme positions. The `ympyra` circle radius equals the curve amplitude, and the motion is anticlockwise. The tarkistus graph shows 3 oscillations in 5.4 s. The `opt-*` figures match their options.
- sim.js implements x = A sin(2πt/T), d as mean |residual|, N = ⌊5/T⌋ and f = 1/T, as the calc box states. The model box says the values are model values and the noise is ≤ 0.25 cm.
