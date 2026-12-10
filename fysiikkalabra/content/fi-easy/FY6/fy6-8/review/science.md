VERDICT: PASS
CONTENT-HASH: acefeb7ce1f7da4f

## Blocking

## Polish
- lessons/FY6/fy6-8/figures.py:317 (opt-* captions) — the alt text calls the points of these hypothetical prediction graphs "Mitatut pisteet", so the graphs are presented as measured data when they only show what each option claims. Fix: "Pisteet ovat …" or "Ennusteen mukaan pisteet ovat …" (C, wording).
- inquiry.json Ennuste 1, opt-line-down / opt-cliff feedback — the figure for the correct option has a slope of 0,30 V/A and E = 1,50 V (the same values as the theory's ui-graph). The feedback's model readings give 0,20 V per ampere and E = 1,60 V. The figure only shows the shape and the option text gives no numbers, so this is not an error. If the figure used the model's values (1,60 − 0,20·I), the student would see the same numbers in the figure and the feedback.

## Checked
- Delta: four option figures added to prediction 1 (layout "figures"); feedback texts unchanged apart from the figure keys.
- Each figure matches its option: flat at 1,5 V; falling straight line; rising straight line; curve that falls slowly and then steeply and stops at the largest current. Points recomputed from OPT_SHAPES, and they match the screenshots fig-2…5.
- Exactly one option is correct (line-down), and its figure is the only straight falling line. No distractor figure can also be read as correct.
- The feedback numbers are consistent: E = U + R_s·I = 1,600 V at both readings, and the slope (1,561 − 1,333)/(1,333 − 0,195) = 0,200 Ω matches "0,20 V per ampeeri".
- Axes 0–2,5 A and 0–1,8 V, the same on all four figures, which are to scale as captioned. The rise figure's start near 1,0 V is acceptable for a wrong option.
- The figures add no physics claim beyond their option text, and no unstated condition (no A or B findings).
- Content hash acefeb7ce1f7da4f was the same at the start and the end.
