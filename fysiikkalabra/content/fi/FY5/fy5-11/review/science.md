VERDICT: PASS
CONTENT-HASH: d1663ae394451b6a

## Blocking

## Polish
- assets/sims/fy5/fy5-11/sim.js:944 — the rako readout rounds θ to whole degrees (b = 8,0 cm shows "9°", 4,0 cm "18°"), while inquiry.json ennuste-3 feedback and the johtopaatos model answer quote 8,7° and 17,6°. Fix: show θ with one decimal, or quote 9° and 18°.
- lesson.md:174 (ripple-model caption) — "raosta, joka on aallonpituuden levyinen … aalto leviää puoliympyröinä koko alueelle". The theory keeps "koko alue" for b < λ, and the sim gives θ = 37° at b = λ. C-level (the contrast caveat is stated); for consistency say "lähes koko alueelle".
- lesson-answers.py:797 — the comment says AP is "30 %" for b = 8 cm; the computed value is 32,6 %. No text quotes it.

## Checked
- One script recomputed every number with my own formulas beside lesson-answers.py: θ(b/λ) from both the discrete source sum and a continuous-slit sinc (8,7/17,6/37,4/90°; koe-4 11,7/23,8/37,4°; b/λ = 3 gives 11,7° again); tarkistus-2 λ = 3,0 cm, b/λ = 1,5, θ ≈ 24°, both mistake values (150; 0,00135); kertaus 20 m and both distractors' units; siirto 55° and the 180° corner-reflector deviation; worked example 50°/50°/40°; exit ticket 65°; pysähdy 0,60 m. All agree.
- Rope image-pulse model: fixed end y(L) = 0 at all times, y_h = −3,0 cm (fixed) and +3,0 cm (free), free end swings to 6,0 cm; force and energy explanations correct.
- Wall sim: incident and reflected crests meet continuously at the wall, wavelet radii r0 match the crest phase, the wavelets' envelope is the reflected front; ray directions correct.
- Slit/obstacle sim: 2D Kirchhoff sum e^{i(kr−π/4)}/√(λr)·Δy is right; Babinet obstacle; obstacle AP values recomputed (84/71/33 %); limits stated in the model box (no reflected wave drawn, uniform depth).
- Huygens derivation of β = α: RHS congruence of ABC and CDA is valid; the angle between wavefront and wall equals the angle between ray and normal.
- Predictions: each has exactly one correct option, and every distractor's feedback gives the right physics and the model values.
- Experiments: initial states, locked variables and measured keys (beta, pinta, yh, suhde, theta) exist in simState and isolate the varied parameter.
- Etsi virhe, tarkistus-1 (one correct; "lengthening λ" is not offered), explain model answers and criteria agree with the theory.
- Scope: reflection, Huygens and diffraction are LOPS FY5 central content; no angular quantities.
- Speech wavelength "noin metrin suuruusluokkaa" is right (0,3–3 m).
