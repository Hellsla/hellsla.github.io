VERDICT: PASS
CONTENT-HASH: 5eeb820de3865f63

## Blocking

## Polish
- lessons/FY6/fy6-12/lesson-answers.py:802 — the comment "the kertaus item is qualitative: ... no numbers" is out of date (lines 838–840 compute the kertaus W = Fs numbers) — delete the line.
- assets/sims/fy6/fy6-12/sim.js:1012 — the comment says "E_p green", but the bar is drawn in ink (INKC), as the lesson and the legend say — correct the comment.

## Checked
- Full review (sim code changed; the button is now "Alusta"): the howto's "*Alusta* palauttaa hiukkasen lähtölevylle, ja liukusäätimen tai hiukkasen vaihto tekee saman" matches `restart()` on the button and on the slider/select events; the 1280 px capture shows the "Alusta" button.
- Sim physics: E = U/d, F = |q|E, constant a, the step to the plate solved exactly; E_p = qV with V = Ex from the negative plate (sign right for the electron); E_k from v, not from |q|U (the calc box says so); 40x electron slow-down (scale 1e-7 / 2.5e-9) as the howto says; the simState keys E, tns, EkeV, EpeV, vkms exist.
- Experiments: koe-1 locks U and the particle and varies d (2.5–10 cm on the 0.5 cm slider); koe-2 locks U and d. Recomputed: E 20 000 / 10 000 / 5000 V/m, t 161.6 / 323.2 / 646.3 ns, E_k 500 eV each time; p / e / alpha 500 / 500 / 1000 eV, 309 / 13 262 / 220 km/s; v_e : v_p = 42.9 ("noin 43").
- Predictions: exactly one correct option each; the distractor feedback is right (E = U : d, the work qEd = qU; the electron goes toward the higher potential and its E_p = −eV falls).
- Model box: v_max = 0.0625c (under 7 %); the weakest-field weight ratio for alpha is 4.9e9 ("vähintään miljardeja"); for the proton in the 5000 V/m of the figure, 4.9e10 ("kymmeniä miljardeja").
- Worked example: symbolic first; E_k = 4.806e-16 J, v = 3.248e7 m/s, 0.108c (relativistic 0.1079c, so ½mv² is justified); 2 s.f. from 3,0 kV.
- Siirto 42.0 km/s and mistakes 1.33 / 29.7 / 41 996 recomputed; tarkistus-2 300 eV (4.8e-17 J), mistakes 30 000 and J-as-eV right; pysähdy 1.0e-7 J and 45 eV; kertaus 1.0e-15 J and distractor 4.0e-15; virhe ΔE_p = −4.8e-17 J = −300 eV; exit −50 eV and 4.8e-16 J.
- Figures: the tasapotentiaali lines are evenly spaced, 50 V per 1,0 cm; the vx graph is to scale (86.4 px/cm, 52.25 px/50 V, triangle ΔV 100 V over 2,0 cm, giving 5000 V/m); the energy bars 200 eV = 110 px for both particles with signs right; the kentta figure shows force red, field green and qE down on +q.
- Causality and contexts: conservative field, zero-level independence, field from higher to lower potential, equipotentials ⟂ field lines; lightning (negative cloud base, electrons toward higher potential, internal energy transferred as heat); aurora 5 kV gives about 4.2e4 km/s; the plasma lamp; all within the FY6 central content "potentiaalienergia ja potentiaali homogeenisessa sähkökentässä".
- Explain model answers and criteria agree with the theory and the summary; the conditions "levosta" and "vain sähköinen voima tekee työtä" are stated where |q|U = ½mv² is used.
