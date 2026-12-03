# Pedagogy audit: fy10-jousivakio (audit, full, round 1)

VERDICT: PASS

## Blocking
None.

## Polish
- [Minor] The box "Miksi juuri nämä akselit?" (Käsittele tulokset) is shown to modes O and OO. The section "Päätät itse" lists "kuvaajan akselit perusteluineen" as the student's own decision in OO, but this box tells OO which axes are right and why (including the l-axis and swapped-axis cases) before the student has chosen. Showing it to O only, or after the student's own choice, would keep OO's decision real. The box does not disclose the Ennusta answer 3 before the measurement, since it sits after Mittaa.
- [Minor] The Ennusta answers are visible one section later. "Teoriaa lyhyesti" states F = kx, the line through the origin, and fig. 3 (line through origin, k = ΔF/Δx). That covers predictions 1–3, so the prediction relies on the student not reading on, as the text asks ("ennen kuin luet eteenpäin"). This suits a confirming FY10 lab (FY5 is a "missing" prerequisite and the page teaches the law). The "Johtopäätökset" step "mikä osui oikeaan" works only if the student wrote the prediction first.
- [Minor] Workload: the page is 11 screens at 390 px. It has nine report parts, an optional extension with a second graph and uncertainty comparison, and the external YO task "Sovella". The Sovella paragraph sits unlabelled after "Arvioi omaa työtäsi", outside any mode box. It depends on an external Yle page. The page says it is needed "ennen omaa mittausta tai työn jälkeen" only in teacher.md. A one-line student-side marker of whether it is optional would help.
- [Minor] The dense "Vihje punnustelineeseen" (about 90 words, O only) packs two methods and a failure case into one block. Splitting it into two list items would be easier on a phone.

## Checked
- investigation.json, investigation.md and teacher.md read in full. Of the captures I opened only page-390-5 (the Suunnittele boxes at 390 px: legible, readable column, mode boxes clear). Everything else is judged from the source and was not seen on the page.
- Learning path: Ennusta → Suunnittele → Mittaa → Käsittele → Epävarmuus → Johtopäätökset → Raportoi → Arvioi. The prediction questions can be argued from physics, and conclusions must compare with the prediction.
- Support by mode (O, OO, I): the supports are graded and I gets only the question. The I mode takes the extension as part of the work.
- Variable control, rack handling (a consistent l0/F choice, with the origin-offset consequence explained), reading height, parallax and equilibrium wait are all prompted.
- The uncertainty method is given (fit error or steepest/shallowest lines), with rounding. The reliability question asks for the direction of systematic effects.
- The distinction between observation, conclusion and assumption is present (Hooke's law tested, "päällekkäiset välit… eivät todistettu samoiksi").
- Misconceptions listed in teacher.md are real and match the page text (l on the axis, one-point k, g/kg, polyline, rack, dense coils, single oscillation).
- Prerequisites link to fy1-3, fy1-4, fy1-8 and the TVT guides. TVT guides are linked, not copied.
- The figure descriptions give a screen-reader user the same data without extra answers (the model figures show no data points).
- Finnish reads fluently at the level of 16–19 year olds; no term issue found. I did not check glossary.json.
- The phone fit was not tested beyond the one capture and the figure-3/4 shots listed in shots.md, and the 1280 px captures were not opened.

## Scores
- 2 Conceptual clarity: 4 (the F = mg step and the axes choice are explained; the origin/rack offset is clear)
- 3 Pedagogical effectiveness: 4 (real prediction and refutable evidence; the OO axes box and the heavy workload are the weaker parts)
- 6 Experimental reasoning and data analysis: 5
- 10 Phone usability of the tasks (pedagogy part): 4 (judged from one 390 px capture and the source)
