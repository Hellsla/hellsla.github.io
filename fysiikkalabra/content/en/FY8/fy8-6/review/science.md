VERDICT: PASS
CONTENT-HASH: 94ca2c8387d11934

## Blocking

## Polish
- inquiry.json:306 (virhe, correct feedback) — "about 0.1 V lower for every LED ... the slope h/e remains": the data's differences run from 0.06 V to 0.12 V, the fit gives h 2.0 % low, and the theory says a varying difference changes the slope — "0.06–0.12 V lower", "the slope stays close to h/e".
- lessons/FY8/fy8-6/lesson-answers.py:79 — `exit-1` computes 470 nm (2.64 V), but the exit ticket asks about 405 nm (3.06 V) — compute 405 nm.
- exit-ticket.json:3 — for a laser diode, "threshold" usually means the lasing threshold current — say "the voltage at which it starts to conduct", or use a violet LED.
- inquiry.json simulaatio `model` — "as in real LEDs" is unconditional, although the theory hedges it (some InGaN LEDs reach hc/(eλ)) — "as in many real LEDs".

## Checked
- One script recomputed every number from the task data, beside lesson-answers.py, and all matched: pysahdy items; 1.97 V; worked example 6.52e-34 (−1.7 %); koe-1 currents 17.8/13.9/11.1/0.11/0 mA; koe-2 U_k 1.880 V; fit k 4.054e-15 V s, b −0.050 V, h 6.49e-34 (−2.0 %); mistakes; siirto 954 nm; tarkistus-2 6.675e-34; exit 3.06 V.
- The solutions and the worked example are symbolic first, their units are right, and the rounding is justified. The direction of the siirto check (real λ shorter) is correct.
- Model: eU_k ≈ E_g ≈ hf with its conditions stated. Extra voltage gives brightness, not colour, and the surplus becomes internal energy (guardrail wording). The intercept is explained. Within FY8's scope.
- Each prediction has exactly one correct option, and every distractor's feedback has correct numbers and physics.
- koe-1 locks U and varies λ; koe-2 locks λ and varies U. The adapter keys exist and simState gives I.
- sim.js implements the stated model (s, R and the six U_k values). The circuit polarity and the voltmeter placement are right, and the 30 mA limit is stated.
- Figure coordinates checked: iu intercepts 1.88/2.30/2.52 V, sovitus points, line and slope triangle, spektrit 630 nm with FWHM ≈ 20 nm, ryhma line through (4.6; 1.80) and (7.0; 2.80).
- The explain models, the criteria and the exit ticket agree with the theory.
