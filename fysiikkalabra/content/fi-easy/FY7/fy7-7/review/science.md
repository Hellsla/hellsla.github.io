VERDICT: PASS
CONTENT-HASH: 675b7a2bf22c879b

## Blocking

## Polish
- lesson.md `### Tehollinen arvo` — "Generaattorin jännitteen huippuarvo $e_0$ on sama suure kuin tässä $U_0$" holds when the voltage lost inside the coil is negligible; a fair simplification (C) — "kun käämin oma resistanssi on pieni" would make it exact.

## Checked
- Every numeric answer and named mistake recomputed with my own formulas: worked example 6,786 V and 4,798 V, siirto 15,99 V, tarkistus-2 12,30 A, mains 325 V; all agree.
- Peak voltage found numerically from −N ΔΦ/Δt at 1, 2 and 4 Hz: 1,257, 2,513 and 5,027 V, as in the feedback and the model answer.
- Simulation run on this language's page at the koe-1 and koe-2 values: e0, U and T match; N and B (N and f) are locked, so one parameter varies.
- sim.js: Φ = BA cos θ, e from the flux by the induction law; the cross and dot agree with v × B at both sides.
- The angles φ, θ in the derivation and θ in the simulation are the same angle; the derivation from e = vBl gives NBA · 2πf.
- Figures viewed: Φ and e a quarter period apart, coil positions right, power curve mean ½P₀.
- Conditions stated: uniform field, steady rotation, one pole pair, resistive load for P = UI.
- Choices: one correct option each, feedback right; exit ticket agrees with the theory.
- Wind power: 19,8 TWh at 24 % gives about 83 TWh of consumption, a consistent figure.
