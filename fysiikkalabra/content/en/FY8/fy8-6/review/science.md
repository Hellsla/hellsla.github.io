VERDICT: PASS
CONTENT-HASH: 5cb5d6eb96831c03

## Blocking

## Polish
- exit-ticket.json:3 — for a laser diode, "threshold" usually means the lasing threshold current — say "the voltage at which it starts to conduct" (carried over).
- inquiry.json, *Find the error*, first feedback — "about 0.1 V lower … for every LED": the data give 0.06–0.12 V — write "0.06–0.12 V lower" (carried over).
- inquiry.json, simulation model box and experiment 2's solution — "as in real LEDs" is unconditional, while lesson.md says the difference is no universal value — write "as in many real LEDs" (carried over).

## Checked
- Read in full: lesson text, inquiry.json, exit ticket, the physics part of sim.js; the diff since the last PASS is one line of figures.py (the points of the figure `ryhma` in check 2).
- The new points of `ryhma`: my own least-squares line through them is U = 0.4167·f − 0.117 (f in 10¹⁴ Hz), so it passes through (4.6; 1.80) and (7.0; 2.80) to 0.0001 V. The drawn line is now really the fitted line; the residuals are at most 0.021 V.
- Check 2 from that line: h = 6.675·10⁻³⁴ J s, answer 6.7·10⁻³⁴ within the tolerance; both mistake values are right.
- Those LEDs' voltages (1.89, 1.93, 2.12, 2.41, 2.67, 2.97 V) lie below hc/(eλ) by 0.08–0.12 V and rise with frequency, as the theory says.
- Six-LED data: slope 4.054·10⁻¹⁵ V s, constant −0.050 V, h = 6.494·10⁻³⁴ J s (−2.0 %): agree.
- Model currents at 2.20 V and the red LED's table from 1.50 to 2.40 V, U_k = 1.880 V: agree with my formula.
- Worked example 6.5148·10⁻³⁴ J s (−1.7 %), transfer 953.8 nm, stop tasks 2.5 V, ratio 1.4 and 6.7·10⁻³⁴, exit ticket 3.06 V: agree.
- Theory figures, rendered: bands, spectra, I–U curves with U_k 1.88, 2.30 and 2.52 V, and the fitted line below zero at f = 0.
- One right option in each choice; the feedback is right. Hash the same at the start and the end.
