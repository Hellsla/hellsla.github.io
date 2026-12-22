VERDICT: PASS
CONTENT-HASH: 5092b4e5ba4a6d4d

## Blocking

## Polish

## Checked
- sim.js diff against origin/main: only drawing code changes (a pale edge under the field lines, the coil's shadow, the tube gradient, shaded copper strands, highlights on the current marks, the probe rod, the pole discs, a glow under the B(x) curve and round the probe point). `field()`, the `B`/`Bc`/`Blong`/`n` readouts, `simState`, the adapter, the controls and every position are unchanged, so the model is still the finite-coil axis formula stated in the `model`/`calc` boxes.
- The extra "after" captures (390/1280 px): N is at the right for dir 1 and at the left for dir −1, matching the right-hand rule for front strands carrying current down (m along +x). Inside the coil the arrows point from S to N, outside they run from N back to S, and the current marks move the right way. The glow is centred on the curve, so it does not shift any reading. With N = 400, I = 3 A, l = 10 cm the peak is 14.0 mT, which fits the 16 mT axis. The probe readings shown match the model: 1.18 mT at x = 8 cm, and 0.63 mT at the end of the 40 cm coil.
- I recomputed every number in one script with my own formulas, and all agree. The model values: load 1.23 mT (long-coil formula 1.26 mT); koe-1 2.46 → 1.25 mT; koe-2 2.46 / 2.41 / 1.25 / 0.36 mT. The fit: A = 2.465 mT/A, ΔA = 0.012 mT/A, B₀ = 0.035 mT. μ₀ = 1.23·10⁻⁶ Vs/(Am), relative uncertainty 1.74 % → 1.7 %, finite-length factor 0.983, so the corrected value is 1.254·10⁻⁶.
- Worked example 12.6 mT and ×250, the pysähdy 2.51 mT, the wire figure's 200/100/50 µT (pixel scale checked), error-spotting 5.0·10⁻⁵ T vs 5.0 mT, transfer 0.27 A, check 2 1.5 mT and ×30: all correct. The mistake values (123, 1233, 0.49, 1.25, 26.5, 3.33, 0.015, 9.42) each match the error their feedback names.
- Right-hand-rule items (down current gives clockwise; clockwise seen from P means P is S; anticlockwise towards you means N; tarkistus-1): each has exactly one correct option, and the distractor feedback is right.
- Formula conditions are stated where the formulas are used: long wire, other wires far away; coil long compared with its width, air inside, centre far from the ends; about half the field at the ends. The scope stays within the LOPS FY7 content (field of a wire and a coil, the LOPS coil measurement).
- The experiments isolate the varied parameter: koe-1 locks I, N, x and dir and varies l; koe-2 locks I, N, l and dir and varies x. `simState` provides B and n at those values.
- The electromagnet's mechanism (domains aligned, soft iron loses its magnetisation) agrees across the theory, the explain model answer and the hook.
- The coil-fit figure's points and line agree with the table and the fit.
