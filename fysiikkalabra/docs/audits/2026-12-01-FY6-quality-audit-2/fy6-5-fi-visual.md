VERDICT: PASS
CONTENT-HASH: e32cb3f3905b9185

Audit (full, round 1). No Critical or Major findings. Captures current for this hash.

## Blocking
- none

## Polish (lesson)
- [Minor] lesson.md, figure `potential-graph` (fig-6-390, theory-1280-3) — the gridline at 3 V runs through the label "$-6{,}0\,\text{V}$" — NOTES §3 "a line never runs over a label" — move the label right of/below the line or add a white label background.
- [Minor] sim (sim-1280) — the ground symbol overlaps the label $F$; the red and grey meter leads cross over the $R_3$ branch and the circuit. At 390 px canvas text is about 8–9 px and the thin wires are hard to read (the fullscreen button helps) — shift the $F$ label; route the leads around the circuit; consider larger canvas type on a phone.
- [Minor] lesson.md Esimerkki — the example gives $R_2 = 60\,\Omega$, $R_3 = 30\,\Omega$ (so $I_3 = 0{,}20\,\text{A}$) while the chapter's figures and Yleinen virhekäsitys use $R_2 = 30\,\Omega$ ($I_2 = 0{,}20\,\text{A}$); the Sijoitus jumps from $\tfrac{1}{R_{23}}$ straight to $R_{23} = 20\,\Omega$ — swap the resistor labels or say that the example is a different circuit; add the step $\tfrac{1}{R_{23}} = \tfrac{1}{20\,\Omega}$. (For science/pedagogy: none, only numbering.)
- [Minor] lesson.md Finnish — "Lintu on rinnakkainen haara jalkojen välissä olevalle johtimen pätkälle" is clumsy: "Lintu on kytketty rinnan jalkojen välisen johtimenpätkän kanssa". "Siksi rinnakkaisten haarojen yli on sama jännite." (end of Kierros silmukassa) reads as a conclusion but repeats a premise: "Tämä vahvistaa, että rinnakkaisten haarojen yli on sama jännite."
- [Minor] exit-ticket.json 2 — display maths followed by a full stop (`$$…$$.`) leaves a stray period; drop it.

## Exercises
- [Minor] exercises.json L3-04 (two-source, three-branch circuit) and L3-05 (voltage divider with load) have no circuit figure, only a verbal description with source orientation; a figure would cut reading load (`fy6-5/ex-…` new figure) — add if a figure round is run.
- [Minor] `fy6-5/ex-graph` (5-5) — y ticks every 2 V on 1 V gridlines, so the 9 V and 7 V levels are read between labelled ticks; the 1 V grid appears only in the alt text — label every odd gridline or say "ruudukon väli 1 V" in the task.
- [Minor] shared template (5-4, 5-19 at 1280) — the expand button top-right touches the first text line of long tasks; fix in the component, not per task.
- Solutions: all set apart with the step order principle → formula → substitution → answer → Järkevyys; units, `\cdot`, decimal commas and significant figures consistent; no plain quantities seen.

## Checked
contact-1/2/3/5; fig-1…6-390; sim-390, sim-1280; theory-1280-1/2/3; example-390-1/2; exp-koe-1-390-2; open-ennusta-1280-1; open-exit-1280; open-exercises-1280-1/-2; open-exercises-L3-1280-3; exercises.json, exit-ticket and solutions read as text. Not opened individually: stage-* 390 captures, open-tarkista, remaining L2/L3 exercise captures (seen only on contact sheets).

## Scores
illustrations 4 — clear, consistent palette; small label/gridline and sim-lead collisions
typography 5 — aligned chains, units and decimal commas consistent, nothing clipped
Finnish 4 — fluent and glossary-consistent; two clumsy sentences
accessibility 4 — good alt texts; sim canvas text small at 390 px
