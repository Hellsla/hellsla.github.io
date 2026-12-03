AUDIT (not a gate review). VERDICT: PASS
CONTENT-HASH: b1a896e1400b409c

## Blocking (Critical / Major)
- none

## Findings
- [Minor] lang/fi.json exam.total_note (stage-kokeen-pisteet-390) — "Monivalinnat pisteyttää sivu, kun avaat…": plural nominative with a singular verb reads as a subject–verb disagreement. Fix: "Sivu pisteyttää monivalinnat, kun avaat niiden mallivastauksen."
- [Minor] tasks.json fy6-k1 e) — "$3{,}0$ minuutissa", "$5{,}0$ tuntia" are quantities with the unit as a plain word (untouched reviewed text). Fix: "$3{,}0\,\text{min}$:ssa", "$5{,}0\,\text{h}$".
- [Minor] lessons/FY6/koe/figures.py fy6-k6-setup (fig-6-390, stage-osa-3-390-1) — "eristetanko" and "vaaka" labels use size 20 (under the 24 px rule, ~9 px at 390); "vaaka" touches the scale's edge. The same size 20 is used for fy6-k6-graph point labels (fig-7-390) and k2 graph annotations (fig-4-390), which are cramped around the 189 mA / 5,4 V dashes. Fix: size 24 and move "vaaka" 8 px right.
- [Minor] stage-osa-3-390-1 (k6) — the setup figure comes after the data table, not right after the paragraph it explains ("kuva"). Fix: place the figure after the paragraph, table after it.
- [Minor] fy6-k1 g/i, fig-3 (A–D) and fy6-k3 figure (fig-5-390) — qualitative graphs and the two LED circuits do not say "kaavio, ei mittakaavassa"; the second "220 Ω" label of kytkentä 1 sits between the resistors and could be read for either. Fix: say schematic in the description; place the label on the resistor's right side.
- [Minor] solutions.md (k1 e, k6 a …) — "$$aligned$$." leaves a lone full stop on its own line after display maths. Fix: end the sentence inside the maths or drop it.
- [Minor] fy6-k1 d) — question names L1 and L2 only; the figure has a third lamp L3 that lights when K closes and is not introduced. Fix: "Kuvan piirissä lamput L1, L2 ja L3 ovat samanlaisia…".

## Checked
top-1280, FY6-koe-fig-1…fig-7-390 (switch, battery graph, I–t graphs, U–I graph, LED circuits, k6 setup, F–r⁻² graph), stage-kokeen-pisteet-390, stage-osa-1-390-1, stage-osa-3-390-1, contact-1, -2, -3, -5, -6, -9 (other contact sheets and page parts not opened). Source read: tasks.json, solutions start.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
