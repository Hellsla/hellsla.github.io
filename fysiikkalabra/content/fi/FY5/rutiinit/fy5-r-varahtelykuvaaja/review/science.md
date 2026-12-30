VERDICT: PASS
CONTENT-HASH: d04bc63d35cbd192

## Blocking
None.

## Polish
- Carried from the previous report, not re-examined: in `kuvaaja-c` (T = 1600 ms) the curve ends at 1980 ms, just before the second crest (2000 ms), so "huipusta seuraavaan huippuun" cannot quite be read there; the zero crossings at 0 and 1600 ms give T.
- The fi-easy alt text no longer says that the curve is wave-shaped; fi and en do ("siniaalto", "a sine wave").

## Checked
- Delta review on alt text only: commit d8086b3a3f changes `kuva_alt` in fi, en and fi-easy and nothing else. Formulas, answers and feedback were judged in the previous PASS and not recomputed here.
- Alt text against the pictures, viewed: `kuvaaja` 0, 4 cm at 200, 0 at 400, −4 cm at 600, 0 at 800 ms; `-b` 0, 3 cm at 300, 0 at 600, −3 cm at 900, 0 at 1200 ms; `-c` 0, 5 cm at 400, 0 at 800, −5 cm at 1200, 0 at 1600 ms. All match, for all six variants (`voima*`, `massa*`).
- Axes and units (x in cm, t in ms) match the pictures.
- Only points on the curve are given: no period or amplitude is named, and ms → s is left to the student.
- fi, en and fi-easy give the same numbers in every variant.
