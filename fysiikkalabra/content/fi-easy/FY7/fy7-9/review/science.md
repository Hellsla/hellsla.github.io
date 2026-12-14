VERDICT: PASS
CONTENT-HASH: f9b864c83126fd57

## Blocking

## Polish

## Checked
- Rendered the current `_opt_peak` figures from lessons/FY7/fy7-9/figures.py. In all four options the 6000 K marker is at h = 1.6, above the 3000 K peak (1.0). Height no longer separates the "taller" option from the others, and the correct option no longer shows an equal-height peak. My previous Blocking finding is fixed.
- Marker positions: half at λ0/2 (correct), double at 2λ0, taller at λ0, quarter at λ0/4. Each matches its option text and the `figure` id in inquiry.json.
- The dashed reference is Planck's law scaled to the peak at λ0, so its shape is right.
- Alt texts (figures.json, Selkeä suomi): "Kuumemmalla kappaleella huippu on aina alkuperäistä korkeammalla" is true for a black body (the peak value grows as T⁵, here 32×), and "pystyviivan korkeus ei ole mittakaavassa" states the figure's limit. The texts say the same as the Finnish source alts. They do not reveal the peak position.
- Wien: 2.898·10⁻³ m·K / 3000 K = 966 nm, and at 6000 K 483 nm. The feedback numbers are right, and exactly one option is correct.
- The diff adds only `layout: figures`, the figure ids and the translated alts. No option text, correct flag or feedback changed.
- Hash the same at the start and at the end.
