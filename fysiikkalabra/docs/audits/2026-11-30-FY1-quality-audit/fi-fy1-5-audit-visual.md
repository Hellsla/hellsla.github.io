AUDIT (visual, full) fy1-5, content hash 1814c2be4d581b22 (unchanged at end)

## Blocking
- none

## Findings
- [Minor] lesson.md "yksikkö on metri sekunnissa (m/s)" and "$s$ on paikka (m) ... $v$ nopeus (m/s) ja $t$ aika alusta (s)" - plain units in prose, against the LaTeX-unit rule (Minor if untouched reviewed text, Major if edited) - fix: $\text{m/s}$, $\text{m}$, $\text{s}$.
- [Minor] Esimerkki, tail of stage 7 "Ero $0{,}5\,\text{AU}$ on tätä pienempi" - the difference (143,05 - 142,6) is never stated, "tätä" points to the previous paragraph's 1 AU, and four loose paragraphs after Järkevyys read as a list of remarks - fix: "Mallin ja havainnon ero on 0,45 AU, mikä on pienempi kuin etäisyyden vaihtelu vuoden aikana (noin 1 AU)", and put the comparison in the right order.
- [Minor] fy1-5-sim-390 - canvas graph tick labels ("s (m)", 10-60, 0-10) are about 8-9 px and the Käynnistä/Alusta buttons touch the canvas bottom edge - fix: scale canvas text with width, add a gap.
- [Minor] fy1-5-fig-3-390 (graph) - s0 marked but no tick at 5 m; the y-axis ticks 10, 20 only - fix: add a tick "5" or label "s_0 = 5 m".
- [Minor] fy1-5-example-390-2 stage 5 - the continuation row "+ 0,0088602 AU/vrk · 2922 vrk" has a very small fraction (AU over vrk) - fix: write the unit as \text{AU/vrk}.

## Checked
Captures opened: contact-1 (top, sim, figures 1-3, example, Pohdinta, Ennusta, Tutki), fig-2-390, fig-3-390, sim-390, example-390-2. Motion figure: v blue, brackets equal, clear. Graph figure: two parallel lines, Δt/Δs triangle clear. Fig 4 (line-read style) seen on contact sheet.

## Scores
illustrations 4 - clear motion and graph figures, consistent colours; small tick gap
typography 4 - good chains; a few plain units and tiny fractions
Finnish 4 - fluent; the example's closing remarks unclear
accessibility 4 - alt texts good; small canvas text on phone
