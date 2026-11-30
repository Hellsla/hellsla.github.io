VERDICT: PASS
CONTENT-HASH: f44bdba5bbe0c8fc

## Blocking

## Polish
- inquiry.json:540 (simulation `model`) — "slightly smaller than $\tfrac{hc}{e\lambda}$, as in real LEDs" states as a general fact what the theory (lesson.md:218, 376) hedges as "usually" and "not universal" — write "as in many real LEDs" so the sim box matches the theory.
- inquiry.json:732 (virhe, correct option) — "about $0.1\,\text{V}$ lower … for every LED": the model differences are $0.06$–$0.12\,\text{V}$ (green $0.06$). The round-1 fix holds and the claim is fair as "about", but "$0.06$–$0.12\,\text{V}$" would be exact.
- inquiry.json:454 (hook) — LEDs in parallel with no resistor of their own: in a real circuit the red LED would hold the common voltage down. The thought experiment is fine (C), but "each with its own protective resistor" would match lesson.md:227.

## Checked
- Recomputed every number in one script with my own formulas: $hc/e = 1240\,\text{V nm}$, $1.97\,\text{V}$ (630 nm), $2.5\,\text{V}$ (500 nm), the ratio $1.4$, $h = 6.7\cdot10^{-34}$ from $4.2\cdot10^{-15}$, worked example $6.515\cdot10^{-34}$ ($-1.7\,\%$), siirto $953.8 \to 954\,\text{nm}$, check 2 $6.675\cdot10^{-34}$ ($e/h = 2.42\cdot10^{14}\,\text{Hz}$), exit $3.06\,\text{V}$. All agree with the text and lesson-answers.py.
- Six-LED least-squares fit: $k = 4.054\cdot10^{-15}\,\text{V s}$, $b = -0.050\,\text{V}$, $h = 6.494\cdot10^{-34}$ ($-2.0\,\%$), $kc = 1.215\cdot10^{-6}\,\text{V m}$ (mistake value). The farthest-point check gives $4.05\cdot10^{-15}$.
- Sim model currents: koe-1 at $2.20\,\text{V}$ gives 17.8 / 13.9 / 11.1 / 0.11 mA, blue and violet about 0. Koe-2 gives 0.19 mA at 1.80 V, 1.98 at 1.90, 6.73 at 2.00 and 28.9 at 2.40. The extrapolation gives $1.880\,\text{V}$ (slope $55.5\,\text{mA/V}$), and the 1.70 V mistake is right.
- sim.js implements the stated softplus model ($s = 0.035\,\text{V}$, $R = 18\,\Omega$, the same $U_\text{k}$ table). simState gives lambda, U and I. Koe-1 locks U and varies λ; koe-2 locks λ and varies U. Both isolate the varied parameter.
- Figures: in "iu" the intercepts sit at 1.88 / 2.30 / 2.52 V and the slopes are about $55\,\text{mA/V}$. The "sovitus" points and fitted line match the data (pixel check). In "spektrit" the LED FWHM is about 20 nm, and the laser line is marked as not to scale. The line in "ryhma" passes through (4.6; 1.80) and (7.0; 2.80).
- Predictions: exactly one correct option in each, and each piece of feedback quotes the model values correctly. In the virhe, kertaus and tarkistus-1 items, each distractor is really wrong and its feedback says why.
- Causality: the electron drops across the band gap and emits one photon; $eU_\text{k}\approx E_\text{g}$; extra voltage gives more current, not more photon energy. Excess energy becomes internal energy and is then transferred to the surroundings as heat (guardrail wording).
- Fit guardrails: points "usually" off the line; slope read from the fitted line; the nonzero intercept is explained and the line is not forced through the origin.
- Scope: photon $E = hf$, LED and laser-diode measurements, band gap kept qualitative. All of this is inside the FY8 central contents.
- Worked example and numeric solutions are symbolic first, with units and the limiting figures stated.
