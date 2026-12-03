# fy1-6 visual audit (lesson), hash 7fd2046853f3baf4, fi, round 1

No Critical or Major defects found.

## Findings
- [Minor] lesson.md:12–32 (free-fall figure, fig-3-390): at t = 0 s the holder, the ball and the label `v = 0` sit close together, and the t = 0 and t = 1 s balls nearly touch because 4,9 m is only about 25 px on this scale. Evidence: capture fig-3-390 and the 1280 px figure row. Legible, not wrong. Fix: optional; shift the `v = 0` label a few px right, or leave as is.
- [Minor] lesson.md:45–53 (same-fall figure): between t = 1 s and t = 2 s there is a large empty gap, and the t = 1 s arrows are very short. Evidence: fig-4-390. The gap is honest, since the scale shows what the figure draws. Fix: optional; a note in the description that the arrows are to scale.
- [Minor] exercises.json, task 6-17 (open-exercises-L2 part 9, 1280 px): the model answer runs "…koska [display chain] ei sisällä massaa." The sentence is cut in two by display maths and reads awkwardly. Fix: "Kevyemmän pallon nopeus on sama kuin raskaamman eli $19{,}6\,\text{m/s}$, koska kaava ei sisällä massaa:" then the chain, then the reasoning sentence as its own paragraph.

## Checked
Contact sheets 1 and 5; fig-3, fig-4, fig-5 at 390 px; intro-1280; theory-1280 part 1; sim-1280; example-390 part 1; open-exercises-1280 part 1 and 6; open-exercises-L2 part 9. Hero seen in the contact sheet and intro-1280. Not opened at full size: light-gates (seen in a contact sheet only), the exit ticket, the open-tarkista captures. The deterministic check "answer positions" is marked FAIL in the packet. It is outside my dimensions and I have not judged it.

## Assessment
All figures use the palette, with force/velocity colours consistent (velocity arrows blue). The graph has units and axes, markers are separate from the dashed formula, and the data is labelled by its own description. Maths renders cleanly (aligned chains, thin spaces, decimal comma). The Finnish is fluent and uses the glossary terms consistently (putoamiskiihtyvyys, vapaa pudotus, kiihtyvyys). Phone layout is clean with no clipping seen.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
