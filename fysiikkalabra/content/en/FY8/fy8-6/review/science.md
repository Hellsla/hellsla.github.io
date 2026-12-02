VERDICT: PASS
CONTENT-HASH: f44bdba5bbe0c8fc

## Blocking

## Polish
- inquiry.json:540 (simulation `model`) — "slightly smaller than $\tfrac{hc}{e\lambda}$, as in real LEDs" is stated as general; the theory (lesson.md:218, 376) says "usually" — write "as in many real LEDs".
- inquiry.json:732 (virhe, correct option) — "about $0.1\,\text{V}$ lower … for every LED": the model differences are $0.06$–$0.12\,\text{V}$ (green $0.06$). Fair as "about"; a range would be exact.
- inquiry.json:454 (hook) — parallel LEDs without own resistors; add "each with its own protective resistor" (lesson.md:227).

## Checked
- One script, own formulas: 1240 V nm, 1.97 V, 2.5 V, ratio 1.4, 6.7e-34, worked example 6.515e-34 (-1.7 %), siirto 954 nm, check 2 6.675e-34, exit 3.06 V: all agree with the text and lesson-answers.py.
- Six-LED fit: k = 4.054e-15 V s, b = -0.050 V, h = 6.494e-34 J s (-2.0 %), kc = 1.215e-6 V m (mistake value).
- Sim currents: koe-1 at 2.20 V 17.8/13.9/11.1/0.11 mA, blue and violet about 0; koe-2 extrapolation 1.880 V (55.5 mA/V).
- sim.js implements the stated softplus model ($s = 0.035\,\text{V}$, $R = 18\,\Omega$, the same $U_\text{k}$ table). simState gives lambda, U and I. Koe-1 locks U and varies λ; koe-2 locks λ and varies U. Both isolate the varied parameter.
- Figures: in "iu" the intercepts sit at 1.88 / 2.30 / 2.52 V and the slopes are about $55\,\text{mA/V}$. The "sovitus" points and fitted line match the data (pixel check). In "spektrit" the LED FWHM is about 20 nm, and the laser line is marked as not to scale. The line in "ryhma" passes through (4.6; 1.80) and (7.0; 2.80).
- Predictions: exactly one correct option in each, and each piece of feedback quotes the model values correctly. In the virhe, kertaus and tarkistus-1 items, each distractor is really wrong and its feedback says why.
- Causality: the electron drops across the band gap and emits one photon; $eU_\text{k}\approx E_\text{g}$; extra voltage gives more current, not more photon energy. Excess energy becomes internal energy and is then transferred to the surroundings as heat (guardrail wording).
- Fit guardrails: points "usually" off the line; slope read from the fitted line; the nonzero intercept is explained and the line is not forced through the origin.
- Scope: photon $E = hf$, LED and laser-diode measurements, band gap kept qualitative. All of this is inside the FY8 central contents.
- Solutions symbolic first; rounding justified.
