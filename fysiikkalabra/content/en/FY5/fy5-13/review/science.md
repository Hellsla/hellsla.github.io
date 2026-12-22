VERDICT: PASS
CONTENT-HASH: 4a4ce5577d9fa5d3

## Blocking

## Polish
- inquiry.json `simulaatio.model` — Off resonance the model's driven (loudspeaker) end of a pipe can become a displacement node, for example the closed pipe at 200 Hz and 400 Hz, which koe-2 asks the student to record, or the open pipe at 100 Hz. This happens because the drive sets the pressure at the mouth. The text speaks only about the natural frequencies, so it is not wrong, but a student who reads "nodes 2" at 200 Hz may wonder why the open end is a node — add one clause: "between the natural frequencies the loudspeaker end follows the drive and need not be an antinode".
- inquiry.json `simulaatio.model` — In the same way, at 50 Hz on the string the vibrator end x = 0 is marked A (|U| = a = A = 1.0 mm). This is correct for the model, but it could be noted that the 1 mm marks off resonance belong to the driven end.

## Checked
- I recomputed sim.js's steady state independently: k = 2πf/v − i·0.06/L, U = a sin ks/sin kL, a cos ks/sin kL and a sin ks/cos kL, with the same node and antinode rule. String L = 0.60 m, v = 120 m/s: A = 16.7 mm at 100, 200 and 300 Hz, with 2, 3 and 4 nodes; A = 1.0 mm at 50, 150 and 250 Hz. Closed pipe L = 0.85 m: 16.7 mm at 100, 300 and 500 Hz; 1.0 mm at 200 and 400 Hz; 1.41 mm at 150 Hz. Open pipe: peaks at 200, 400 and 600 Hz. Every number in the predictions' feedback and in the conclusion's model answer matches.
- The resonances emerge from the boundary conditions and are not fed into the model. The ends behave correctly: a fixed or closed end is always a node, and the undriven open end is always an antinode. The peak gain is 1/sinh 0.06 = 16.7. The model box states the damping, the 1.0 mm drive amplitude, that there is no end correction, and that every number is a model value.
- Experiments: koe-1 locks tila, L and v; koe-2 and koe-3 lock tila and L, and v is fixed at 340 m/s for the pipes. The measured keys A, solmut, kuvut and lambda all exist in simState. The ranges reach every peak on the 5 Hz slider steps.
- Worked example: v = 2Lf₁ = 143 m/s and L′ = v/(2f₁′) = 0.433 m. The unknowns are solved symbolically first, the sig figs are justified, and the ratio check is a real check.
- Transfer task: f₃ = 3v/(4L) = 170 Hz. Each mistake value is right with feedback that fits: 113 Hz (2f₁, or v/(2L)), 227 Hz (open-pipe f₂), 56.7 Hz (f₁). Check 2: λ₃ = 4L/3 = 0.80 m, with mistakes 0.40 m and 2.4 m. Error-spotting task: 200 Hz → 100 Hz.
- Every choice item has exactly one correct option, and each distractor's feedback gives the right physics: reflection in opposite phase at a fixed end; 200 Hz for two loops; 300 Hz for the closed pipe; λ₁ = 2L with an antinode in the middle.
- Theory: f_n = nv/(2L) for a string and an open pipe; nv/(4L) with n odd for a closed pipe. Nodes are λ/2 apart and node to antinode is λ/4. The ideal-reflection and end-correction conditions are stated. Summary, exit ticket and tarkistus-3 model answer agree with the theory.
- Superposition animation: wavelength 214 px; the nodes, including the wall, are 107 px apart; the sum's scale 1, 0.707 and 0 at t = 0, T/8 and T/4 follows cos(2πt/T); the reflected wave is inverted at the wall.
- The figures for nodes, string modes and pipes, and the four Tarkistus 1 option figures, match their conditions and captions (screenshots).
- Scope: standing waves and natural frequencies are FY5 central content; no angular quantities.
