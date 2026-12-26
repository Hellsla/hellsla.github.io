VERDICT: PASS
CONTENT-HASH: 81176b0f7b201021

## Blocking

## Polish
- inquiry.json:655 (`siirto`) — the task says only "yksinkertaistetussa mallissa"; that the magnet has one pole pair and that the flux varies as in a coil turning in a uniform field is first said in the solution — add "magneetissa on yksi napapari, ja vuo vaihtelee kuten tasaisessa kentässä pyörivässä käämissä" to the prompt.
- lesson.md, *Pyörivä käämi magneettikentässä* — $f$ in $\varphi = 2\pi f t$ is used before it is defined in the formula section — add "missä $f$ on pyörimistaajuus".
- inquiry.json:492 (`calc`) — the voltage axis of the simulation switches from ±8 V to ±20 V when $e_0$ exceeds 8 V, so curve heights are not comparable across the switch, and no text says so — add one sentence. Koe 1 and koe 2 stay on ±8 V over their whole ranges.
- assets/sims/fy7/fy7-7/sim-spec.md — still says "sivujen induktiovirta" though the model has no load and no current (the student texts are right) — "induktiojännitteen suunta".

## Checked
- All numbers of the worked example, both experiments, `siirto`, `tarkistus-2`, their mistakes and the mains values recomputed from the task data (numerical flux derivative, numerical rms): all agree with lesson-answers.py.
- Changed simulation run in the browser at seven N, B, f settings: e₀, e(θ), Φ(θ) and T match my own formulas; a change of N, B or f starts a sweep from θ = 0.
- Directions in the simulation and the derivation figure: v × B gives the drawn cross and dot; velocities agree with the rotation.
- Φ(t), e(t) and coil positions in the figure agree with e = −N dΦ/dt; the power figure has mean ½P₀.
- Conditions stated: uniform field, steady rotation, start position, one pole pair (pf for p pairs), sinusoidal rms, P = UI for a resistive load only.
- Derivation from e = vBl: two sides, radius b/2, gives NBA · 2πf.
- Each choice has exactly one correct option; distractor feedback is right.
- Koe 1 varies only f and koe 2 only B; the measured keys exist in simState.
- Wind figures are mutually consistent (19,8 TWh at 24 % gives 82,5 TWh consumption; capacity factor 27 %); the source itself was not opened.
- Scope: inside FY7; no self-induction.
