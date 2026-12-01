VERDICT: PASS
CONTENT-HASH: e33eeabe0760019d

## Blocking

## Polish
- content/fi/FY1/fy1-3/lesson.md:124 — "Virhearvio eli **mittausepävarmuus**" names the half-range as the measurement uncertainty, and the paragraph after the range-half figure then says the half-range is "ei yleispätevä tapa määrittää mittausepävarmuutta". The two statements don't contradict each other, but they pull in different directions. (Minor; C) — fix: "Virhearvio on tässä kurssissa arvio mittausepävarmuudesta …".
- lessons/FY1/fy1-3/lesson-answers.py:38 — `inq-ice-corrected` (62,3 °C − 1,5 °C = 60,8 °C) computes a number that appears nowhere in lesson.md or inquiry.json. (Minor) — fix: delete the line, or add the corrected-reading use to the data activity.
- inquiry.json pred-1 (correct option) and exp-1 feedback — "kumoavat toisensa". The theory says "kumoavat osin toisensa", and the model data show a residual of 0,0005 s at n = 40. (Minor; C) — fix: add "osin".

## Checked
- One script recomputed every model value from the G series in sim.js. Exp 1: n = 1 gives 2,18 s (−0,22 s); n = 5 gives half-range 0,25 s; n = 40 gives ero −0,0005 s and half-range 0,26 s. Exp 2: n = 40 mean 2,6995 s, so 0,30 s. Exp 3: half-ranges 0,085 s and 0,525 s, ratio 6,18 → 6,2. The hook readings match the sim's first five.
- The `exp-*` setups lock sat and sys (or n and sys) and vary one parameter. `simState` exposes `mean`, `puoli` and `vir`.
- Worked example: 3,1817 s, Δt = 0,12 s, ε = 3,77 % → 3,8 %. The interval 3,06–3,30 s covers 5 of the 6 results. The example-plot pixel positions reproduce all six values and the bar.
- The error-types figure is to scale: top mean 2,407 s (stated 2,41), bottom mean 2,593 s with shift 0,19 s. The range-half figure: mean marker equals the mean of the dot positions, and the bar is ±(range/2).
- Karkea virhe item: half-range 0,62 s with the outlier and 0,09 s without (×6,9). The mean shifts by 0,19 s. The rule for leaving out an outlier follows the guardrail wording.
- Ice data: mean 1,5 °C, half-range 0,1 °C, ratio ×15. Siirto: 5,44 g, and all four mistake values are correct. Check-2: 2,08 %, reported as 2 %. Exit ticket: 19,9 g and 1,99 % ≈ 2 %.
- Definitions follow the guardrails: virhe (signed, unknown), epävarmuus (positive, not a guaranteed limit), resoluutio vs hand-timing uncertainty, half-range stated as a conservative estimate for the mean.
- Systematic correction: the sign convention is the same in Δx_sys, x = x_lukema − Δx_sys and the zero-scale figure (48,7 − 1,2 = 47,5 g).
- The sim implements the stated model. The model box calls its values model values and says Δt_sat is a typical deviation (G std 0,96).
- LIGO caption magnitude (≪ 10⁻¹⁵ m) is correct. Scope stays within FY1.

## Scores
- 1 Physics and mathematical correctness: **5**. Every number, figure and sim value reproduced; models and their limits stated; only Minor wording findings.
- 6 Experimental reasoning (physics of models and uncertainty): **5**. Random vs systematic error is isolated by locked-variable experiments; uncertainty, resolution, outliers and reference-value correction are handled correctly.

Findings: three Minor, none Critical or Major.
