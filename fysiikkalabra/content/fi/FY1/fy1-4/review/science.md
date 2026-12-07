VERDICT: PASS
CONTENT-HASH: 9881b643abb4db50

## Blocking

## Polish
- inquiry.json ennuste-2, third option's feedback — extrapolates from the measured point 78,5 g to "noin 63 g", while the correct option, koe-2 and the conclusion say about 61 g (best b at k = 0,80 g/ml is 61,5 g; the line is at 77,5 g at 20 ml). Not wrong (least-squares b = 62,3 g), but it reads a raw point against the lesson's own rule — start from the line or say "noin 61–63 g".
- inquiry.json ennuste-1, "origo ja ensimmäinen piste" feedback — 0,44 m against 0,12 m is about 3,6-fold; "noin nelinkertaiseksi" is generous.
- lesson.md pysahdy (interpolointi) — "kuormituksen x" has no quantity or unit.

## Checked
- Recomputed in one script: cart RMS d = 0,758 / 0,379 / 0,122 / 0,436 m at k = 0,30 / 0,40 / 0,50 / 0,60 m/s (best through origin 0,49 m/s); broken-line slopes 0,2; 0,8; 0,5; 0,3; 0,5 m/s; s/t 0,60; 0,40; 0,53 m/s.
- Glass data: d = 61,3 g at b = 0, minimum 1,2 g at b = 61,5 g; residuals 3 above / 3 below.
- Coffee data, b = 80 °C: minimum d = 5,80 °C at k = −1,90 °C/min; residuals positive at both ends, negative in the middle; all four options' feedback right.
- Worked example: 8,0 °C/min, 20 °C, 2,5 min (least squares 7,85; 20,5; 2,48), max residual 0,8 °C; symbolic first; constant power and small losses stated.
- 15 km/h (mistakes 16,7; 0,067), 20 vrk (25; 16), 7,0 h (8,3; 5,5), exit ticket 1,5 m/s and 2,0 m, pysahdy 2,0 m/s: right; extrapolation flagged.
- Figures measured from SVG coordinates (scatter, slope, kettle, cyclist, four option figures): to scale and as captioned.
- sim.js: residuals, RMS d and least-squares line correct; initial values within slider ranges; simState gives d; model box states its assumptions.
- Origin line justified (released from s = 0 at t = 0); outlier and fit wording follow the guardrails.
- Exactly one correct option per choice; each distractor's feedback names its real error.
