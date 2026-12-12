VERDICT: FAIL
CONTENT-HASH: 1463869eb81bbcc6

## Blocking
- lessons/FY7/fy7-9/figures.py:270–301 (figures fy7-9/opt-peak-half, -double, -quarter; inquiry.json Ennuste 1) — B: In the three moving-peak options, the dot that marks the 6000 K peak is drawn at h = 1.0, the same height as the 3000 K peak. Only opt-peak-taller is drawn higher (1.6). So the correct option's picture shows a 6000 K peak no higher than the 3000 K one. In fact the peak value grows as T⁵ (32×). This contradicts lesson.md:266 ("säteilee jokaisella aallonpituudella enemmän … käyrä kokonaan yläpuolella") and the taller option's own feedback ("Käyrä nousee"). Next to the taller option, it suggests "the peak moves, the height stays". — Fix: make the marker show position only. Either draw the vertical line to the top of the plot with no dot of a given height in all four options (taller then differs only by its dashed-curve label), or draw every 6000 K dot above the 3000 K peak (e.g. an off-scale arrow), so that height is not what separates the taller option.

## Polish
- review/shots/fy7-9-fig-2…5-390.png are older than the figures (they still show a drawn 6000 K curve of equal height). Re-shoot before the visual review.

## Checked
- The keys match the options: half → λ0/2 (correct), double → 2λ0, taller → λ0 with h 1.6, quarter → λ0/4.
- Wien: 2.898·10⁻³ m·K / 3000 K = 966 nm, at 6000 K 483 nm. The feedback numbers are right, and only one option is correct.
- figures.json: the four alt texts in Selkeä suomi say the same as the Finnish alts.
- Hash the same at the start and at the end.
