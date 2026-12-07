VERDICT: PASS
CONTENT-HASH: aa560a893cb8af54

## Blocking

## Polish
- inquiry.json ennuste-2, third option's feedback — extrapolates from the measured point 78,5 g to "noin 63 g", while the correct option, koe-2 and the conclusion say about 61 g (best b with k locked at 0,80 g/ml is 61,5 g; the line is at 77,5 g at 20 ml). Not wrong (least-squares b = 62,3 g), but it reads a raw point, against the lesson's own rule — start from the line or say "noin 61–63 g".
- lesson.md Lineaarinen malli — "Sen ulkopuolelta mittaukset eivät kerro mitään" sits next to "Suoraa voi jatkaa … Tulos on vain arvio"; "eivät kerro varmasti" would avoid seeming to forbid the extrapolation the lesson then uses.
- inquiry.json ennuste-1, "origo ja ensimmäinen piste" feedback — 0,44 m against 0,12 m is about 3,6-fold; "noin nelinkertainen" is generous.
- lesson.md pysahdy (interpolointi) — "kuormituksen x" has no quantity or unit.

## Checked
- Every number in the text, options, feedback, solutions and exit ticket is the same as in the reviewed Finnish version (compared by script); figure geometry identical.
- Recomputed in one script: cart RMS d = 0,758 / 0,379 / 0,122 / 0,436 m at k = 0,30 / 0,40 / 0,50 / 0,60 m/s (best 0,49 m/s); broken-line slopes 0,2; 0,8; 0,5; 0,3; 0,5 m/s; s/t 0,60; 0,40; 0,53 m/s.
- Glass data: d = 61,3 g at b = 0, minimum 1,2 g at b = 61,5 g; coffee data (b = 80 °C) minimum 5,80 °C at k = −1,90 °C/min with residuals positive at both ends and negative in the middle.
- Worked example k = 8,0 °C/min, b = 20 °C, t = 2,5 min (least squares 7,85; 20,5; 2,48), max residual 0,8 °C; condition of constant power and small losses kept.
- Numeric answers 15 km/h, 20 vrk, 7,0 h and their mistake values (16,7; 0,067; 25; 16; 8,3; 5,5) right; extrapolation flagged as an estimate.
- Simplified sentences keep the physics: "yleensä" in the fit sentence, outlier not removed automatically, "systemaattisesti eli aina samalla tavalla", origin line justified by the start at s = 0, t = 0.
- sim.js shared with the Finnish page: RMS d and least-squares line correct; initial values within slider ranges; simState gives d; model box states assumptions.
- Exactly one correct option per choice; each distractor's feedback names its actual error.
