VERDICT: PASS
CONTENT-HASH: a982cf33325d2acc

Audit (visual), full. Critical 0 · Major 0 · Minor 4.

## Blocking
(none)

## Polish
- [Minor] fig-3-390 (graph) — the lines are exact points computed from the table values, drawn as measured-looking markers; the text says "Kuvassa jokaisen aineen pisteet ovat omalla suoralla" but nothing says the data are illustrative — fix: say in the figure description/caption "esimerkkiarvoja" or "pisteet on laskettu taulukon tiheyksistä".
- [Minor] fig-2-390 (cubes) — stacked unit "ρ = 0,50 g/cm³" is set in a tiny \tfrac (about 6 px at 390 px, see capture) — fix: write the unit inline as g/cm³ in the figure label.
- [Minor] example-390-1, stage 5 — chain ends "≈ 15,11 kg" and the Tulos block says "15 kg"; four figures shown before rounding to two — fix: end the chain with "≈ 15 kg" or "≈ 15,1 kg" and keep the justification of two figures.
- [Minor] Ydinajatus — "kymmenen kuutiosenttimetrin mäntykuutio" reads as if the cube's edge were 10 cm³ — fix: "mäntykuutio, jonka tilavuus on $10\,\text{cm}^3$".

## Checked
contact-1; fig-1…fig-4-390; example-390-1; theory-1280-1; stage-tutki-390-2; and the exercise captures (L1-1, L2-8, L3-3) for the layout of the opened cards. Contact sheets for the rest of the stages triaged only.

## Scores
illustrations 4 — clear, consistent figures; hero and graph good, small stacked units
typography 4 — KaTeX clean, aligned chains; one over-precise intermediate result
Finnish 5 — fluent, consistent glossary terms, no mechanical phrasing
accessibility 4 — descriptive aria-labels, no overflow; small label text in figures at 390 px
