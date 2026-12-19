VERDICT: FAIL
CONTENT-HASH: 8da539731ae6b9cb

## Blocking
- lesson.md:64 (ripple-model caption) — B: the caption says the gap is one wavelength wide (b = λ), the wave "leviää puoliympyröinä joka suuntaan", and the wave is drawn "yhtä voimakkaana". The image does show an equally bright half circle in every direction. That is only true when b is much smaller than λ. At b = λ the lesson's own model gives a half-amplitude angle θ ≈ 37° (koe-3 at b = 2,0 cm, λ = 2,0 cm; continuous slit 37,1°), and the amplitude falls towards 0 near 90° (15 % of the forward value at 60°). So the caption contradicts the simulation and the experiment table the student has just filled in. — Fix: either say the gap is clearly narrower than the wavelength (b < λ, matching figure 4's right panel), or keep b = λ and add that the wave is weaker towards the sides and the picture evens the brightness out.

## Polish
- lesson.md:30 — "eikä mikään vedä sitä alas" is loose wording. The rope's tension does pull the ring back down after it overshoots to 2A. Better: "mikään ei pidä sitä paikallaan", so the ring overshoots and then pulls the rope back up.
- inquiry.json ennuste-3 / johtopaatos / ennuste-1 feedback quotes θ = 8,7° and 17,6°, but the sim's readout rounds to whole degrees (9°, 18°; seen in shot exp-koe-3). Quote the angles as the readout shows them.
- lesson.md Diffraktio — "selvästi aallonpituutta kapeampi, eli b < λ" treats b < λ as "clearly narrower". In the model θ only reaches 90° when b ≲ 0,6 λ (b/λ = 0,75 gives about 54°). This is a fair simplification (C), but "esim. b ≤ λ/2" would match the sim better.

## Checked
- One script recomputed every number with my own formulas: kertaus 20 m and its distractors 1,25 / 0,050; ennuste-1 60°; siirto 55° (and the total turn of 180°); tarkistus-2 b/λ = 1,5 and its mistakes 150 and 0,00135; exit ticket 65°; worked example 50°/50°/40°. All agree with lesson-answers.py.
- The half-amplitude angles of a continuous slit (sinc = ½: 8,68°; 17,56°; 37,1°; 90°; koe-4 11,6°; 23,7°; 37,1°; tarkistus-2 23,7°) match the sim's discrete sum within 0,3°.
- sim.js rope: the image-pulse model gives y_h = ∓3,0 cm at t ≥ 3 s, a fixed end at 0 and a free end swinging to 6,0 cm. The readout and simState yh are correct.
- sim.js wall: β = α. Incident and reflected crests meet on the wall, the wavelet radii are tangent to the reflected crests, and the directions are correct.
- sim.js gap and obstacle: the 2D Kirchhoff kernel e^{i(kr−π/4)}/√(λr)·Δy is normalised so that a wide gap gives the plane wave. Babinet is used for the obstacle. Reflection from the barrier is left out, and the model box says so.
- Experiments 1–4: the setups isolate the varied parameter, the measured keys exist in simState, and the slider ranges and steps reach the quoted values.
- Huygens derivation of the law of reflection: the triangles ABC and CDA are congruent by the hypotenuse-leg rule, which is correct, and figure 6 agrees.
- Every prediction and check has exactly one correct option, and each distractor's feedback says correctly why it is wrong.
- The pier pause (0,50 m against λ = 20 m) and the door-and-speech comparison (λ ≈ 1 m) are fine.
- Scope: reflection, Huygens and diffraction are inside FY5's central contents.
