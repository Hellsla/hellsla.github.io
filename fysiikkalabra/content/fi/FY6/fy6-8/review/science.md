VERDICT: PASS
CONTENT-HASH: b839d5d9c1fda86f

## Blocking

## Polish
- lessons/FY6/fy6-8/figures.py:315-317 (option figures' alt text) — "Mitatut pisteet ovat …" calls the points of four hypothetical predictions measured; three of the shapes are wrong on purpose — consider "Pisteet ovat …" (or "Ennustetut pisteet").
- lessons/FY6/fy6-8/figures.py:305 (opt-line-down) — the correct option's figure falls 0,30 V per ampere from 1,5 V, while the experiment's model battery (feedback numbers) has E = 1,60 V and R_s = 0,20 Ω; not an error (it matches the ui-graph battery and only shows the shape), but a student comparing after koe-1 sees a different slope. Optional: draw it from E = 1,60 V, R_s = 0,20 Ω.

## Checked
- Delta scope: only `layout: figures` and one `figure` per option of ennuste-1 added; option texts, `correct` and feedback unchanged (feedback numbers rechecked: E = 1,561 + 0,20·0,195 = 1,600 V, U(1,333 A) = 1,333 V, slope 0,200 V/A).
- Each option figure matches its option: flat 1,5 V constant; line-down linear decreasing; rise linear increasing 1,05→1,40 V; cliff slowly then ever more steeply falling (1,48→0,34 V) and ending abruptly.
- Exactly one correct option (line-down), and its figure is the only straight decreasing line; recomputed all 32 plotted points from OPT_SHAPES, all inside the 0–2,5 A × 0–1,8 V axes; the figure "mittakaavassa" is to scale (screenshot fig-5 checked).
- No figure discloses the verdict; the feedback is still gated after koe-1.
- Hash identical at start and end.
