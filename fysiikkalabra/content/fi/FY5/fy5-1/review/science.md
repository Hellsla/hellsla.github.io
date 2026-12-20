VERDICT: PASS
CONTENT-HASH: 641e3722fe15f3af

## Blocking

## Polish
- inquiry.json simulaatio.model — "Kaikki kulmat $0^\circ$–$180^\circ$ kiertävät mutteria aukeamissuuntaan" also covers $0^\circ$ and $180^\circ$, where $r = 0$ and nothing turns — write "Kulmat $0^\circ$–$180^\circ$ kiertävät mutteria vastapäivään tai eivät lainkaan (kulmilla $0^\circ$ ja $180^\circ$ $M = 0$)" or similar.
- inquiry.json virhe, cos option feedback — "Lauseke $Fd\cos\alpha$ vastaisi voiman varren suuntaista komponenttia" sounds as if the expression were the component. Better: "$F\cos\alpha$ on voiman varren suuntainen komponentti, joka ei kierrä mutteria".

## Checked
- One script recomputed every number (worked example 76,1 Nm < 80 Nm, 84 Nm at 90°; kertaus 588,6 N; virhe 20/10/17,3 Nm; siirto 135,3 Nm and its mistakes 176,6/113,5/270,5; check-2 1,9/7,6/−1,9; exit 20/25 Nm; exp-1 F = 30 Nm/d; exp-2 r and M at each angle). All agree with lesson-answers.py and the text.
- Sim model: r = d sin α, M = F r, thresholds 30/60 Nm hidden. On the slider grids (F 10 N, d 0,05 m, α 15°) the smallest opening forces are 300/200/150/100 N, so exp-1's model answer holds. In exp-2 the rusty nut opens at 90° and 60° and stays shut at 45°, 30° and 150°, as the feedback and model answer say.
- Experiments: exp-1 locks the nut and α = 90° and varies d; exp-2 locks the nut, F and d and varies α. simState gives F, d, alpha, r, M and tulos. Changing the nut clears the chart, so data from the two nuts is never mixed.
- Sim directions: the force turns α counterclockwise from the handle, so 0 < α < 180° gives counterclockwise (opening) rotation. The moment arc and the opening animation are counterclockwise too. No rotational dynamics, so FY5 scope is respected.
- Hero: pushing down on a handle that points left gives a counterclockwise moment, which loosens the nut. Exit ticket 3 (right end pushed down: clockwise, negative) is correct.
- Figures: the door forces (F₃ has its line of action through the hinge), the arm r ⊥ line of action with r < d at α ≈ 60°, the sign figure, and the triangle where r is the side opposite α so r = d sin α. All are correct.
- Definitions (momentti, voiman varsi, vaikutussuora, kiertoakseli) match the glossary. Nm is kept apart from J. "Levossa, kiinteä akseli, kokonaismomentti ≠ 0 → alkaa kiertyä" states its conditions.
- The worked example solves symbolically first (M = Fr → M = Fd sin α). It rounds to 2 sig. figs because of 0,35 m, and the check at 90° is a real check.
- Predictions: exactly one correct option in each. Every distractor's feedback gives the right mechanism (the parallel component's line of action passes through the axis; the locked door still has a moment).
- The explain criteria and model answers match the theory and the sim's model values.
