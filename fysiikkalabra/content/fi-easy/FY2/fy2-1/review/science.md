VERDICT: PASS
CONTENT-HASH: fdb2d813fd1a1399

## Blocking

## Polish

## Checked
- Delta only: in Ennuste 1 the choice now uses `layout: figures`, and each of the four options shows one figure (opt-ek-all, -zero, -more, -less). The option texts, the feedback and the correct flag are unchanged, and the one correct option is still "E_p = 0, E_k = 981 J".
- Recomputed from the task text: m = 981 J / (9,81 m/s² · 2,0 m) = 50 kg. With the bottom as the zero level and no friction, E_p = 0 and E_k = 981 J at the bottom.
- figures.py `_bottom_option` draws on a linear axis, 0–1200 J, and the same dashed line at 981 J appears in every option, so "mittakaavassa" holds. The bars are 981, 0, 1150 and 650 J, as the selkeä suomi alt texts in figures.json say. Checked against the captures fig-2…fig-5.
- Each figure matches its option's claim. all: the E_k bar reaches the 981 J line exactly. zero: both energies are drawn as zero lines. more: the bar is above the line. less: the bar is below the line. In every figure E_p = 0.
- No figure shows the verdict, and none adds a quantity. The figures introduce no physics beyond FY2 scope.
- Hash checked at the start and at the end: unchanged.
