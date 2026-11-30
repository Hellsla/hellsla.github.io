VERDICT: PASS
CONTENT-HASH: 3b91e736d1ed8efb

## Blocking

## Polish
- inquiry.json ennuste-3, johtopaatos — the feedback and model answer quote the spreading angle as $8{,}7^\circ$, $17{,}6^\circ$ (and lesson-answers $37{,}4^\circ$), but the sim's readout rounds θ to whole degrees (`tx(theta, 0)`: the student records $9^\circ$, $18^\circ$, $37^\circ$) — quote the values as the readout shows them, or show θ to one decimal in the readout.
- lesson.md:174 (caption of ripple-model-single-slit) — says the gap is "aallonpituuden levyinen" and the wave spreads "koko alueelle", while the text (lesson.md:166) and the sim reserve whole-area spreading for $b < \lambda$ (at $b = \lambda$ the model gives θ ≈ 37°, far-field amplitude zero at 90°) — say "suunnilleen aallonpituuden levyinen" and "leviää laajalle" or note the decreasing amplitude to the sides (the caption already half-says it).
- lesson-answers.py:797 — comment says the obstacle amplitude for $b = 8{,}0\,\text{cm}$ is 30 %, the code gives 32,6 % (my continuous Kirchhoff integral 32,5 %) — fix the comment (not shown to students).

## Checked
- One script recomputed every inquiry, example, exit-ticket and lesson-answers number with own formulas: kertaus 20 m and both distractor values with their unit arguments; ennuste-1/koe-1 60°; siirto 55° with the corner-reflector 180° check; tarkistus-2 λ = 3,0 cm, b/λ = 1,5, mistakes 150 and 0,00135; esimerkki 50°/50°/40°; exit ticket 65°.
- Sim diffraction angles against the continuous single-slit result |sinc| = ½ (8,7; 17,6; 37,1; 90; 11,6; 23,7°): the λ/8 discrete sum agrees within 0,3°; Babinet obstacle amplitudes agree with a fine continuous integral (84, 71, 32 %).
- sim.js: 2D Kirchhoff kernel $e^{i(kr-\pi/4)}/\sqrt{\lambda r}$ correctly normalised (plane wave recovered for an open aperture); reflected crests meet incident crests on the wall; wavelet radii from wall points are the right phase delay; image-pulse rope model gives −3,0/+3,0 cm and the free end's 2A.
- Limits stated in `model`: no reflection from the barrier drawn, uniform depth, magnified rope amplitude, model values.
- Experiments: koe-1, koe-3, koe-4 lock tila and the other parameter; simState carries beta, pinta, yh, suhde, theta at those values (yh null until t ≥ 3 s, as the howto says).
- Each choice has exactly one correct option; distractor feedback physics right (rigid wall does no work, amplitude does not change direction, b/λ governs spreading).
- Huygens derivation of β = α (RHS congruence of ABC and CDA) and the angle-transfer argument in the example are sound.
- Rope reflection mechanism (third law at the fixed end, frictionless ring at the free end) is the right level (C).
- Speech wavelength ~1 m for the doorway claim: f 100–1000 Hz gives 0,3–3 m, fine.
- Scope: reflection, Huygens, diffraction within FY5 central contents and the slot's täsmennys; no interference formulas.
