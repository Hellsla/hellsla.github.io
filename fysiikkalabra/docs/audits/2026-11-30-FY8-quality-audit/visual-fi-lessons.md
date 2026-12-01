# FY8 quality audit: visual and editorial review, Finnish lessons fy8-3, fy8-9, fy8-14

Mode: audit (full), round 1. Hashes at start and end: fy8-3 `6cec3f9be57d96fd`, fy8-9 `b2e495e2487ce941`, fy8-14 `b52b55099c190c30` (unchanged). Paths are under `content/fi/FY8/<id>/`. Evidence is from the captures in `review/shots/` named below. Deterministic checks (layout, a11y) were green in all three packets and are not repeated.

## fy8-3 Vetyatomin energiatasot ja Bohrin malli
**Verdict: PASS** (no Critical or Major finding seen).

Findings (all Minor):
- [Minor] lesson.md, figure `bohr` (`fig-4-390`, `theory-1280-2`): the leader line from the label "$n = 1$" ends at the centre but crosses the $n = 3$ and $n = 2$ rings, so it is unclear which ring is $n = 1$ (the innermost ring around $p^+$ is tiny and unlabelled). Fix: label the innermost ring directly or end the leader on it.
- [Minor] figure `spectrum` (`fig-5-390`): the transition labels "$\infty \to 2$ · $6 \to 2$ · $5 \to 2$ · $4 \to 2$" sit in one tight row under the axis, and the thin leader lines cross; "434" is lifted above the other numbers. Fix: stagger the labels or place each directly under its line.
- [Minor] Worked example, stage 5 (`example-390-1`): intermediate values carry five digits ("$1{,}8889\,\text{eV}$", "$6{,}5647 \cdot 10^{-7}\,\text{m}$") and the result is given with three. The exercise solution L2 (`open-exercises-L2-1280-3`) shows "$620{,}00\,\text{nm}$" and then "$6{,}2 \cdot 10^{2}\,\text{nm}$". Fix: one sentence that guard digits are kept in intermediate steps, or drop the trailing zeros in the last row.
- [Minor] Exercise solution L2 (`open-exercises-L2-1280-3`): the sub-heading "SIJOITUS" is followed by the bare word "Tulo" before the chain, which reads as a fragment. Fix: "Lasketaan ensin tulo $hc$."
- [Minor] Simulation (`sim-390`): label "$n = 1$" of the innermost ring touches the proton; the "Siirtymä" button at the top reads like a heading. Fix: shift the label; no change needed to behaviour.

Good: hero (`intro-1280`), `levels` and `absorption` figures are clean, consistent in palette, LaTeX labels; the `levels-task` figure (`fig-6-390`) gives all four values on a 1 eV grid.

## fy8-9 Hajoamislaki ja puoliintumisaika
**Verdict: PASS** (no Critical or Major finding seen).

Findings (all Minor):
- [Minor] lesson.md, "Puoliintumisaika": "kahden puoliintumisajan kuluttua jäljellä on neljäsosa eikä mitään" is ungrammatical (double negation missing). Fix: "…jäljellä on neljäsosa eikä ydinjoukko ole kokonaan hävinnyt" or "eikä tyhjää".
- [Minor] Section "Hajoamisvakio ja aktiivisuus" (`theory-1280-3`): the technetium calculation is an inline chain with tiny nested fractions, "$\tfrac{0{,}693}{6{,}01 \cdot 3600\,\text{s}} \approx 3{,}20 \cdot 10^{-5}\,\tfrac{1}{\text{s}}$", and is hard to read inside a sentence. Fix: a display row with the quantity first.
- [Minor] Figure `kuvaaja` (`fig-3-390`): the dashed level at $\tfrac{1}{8}N_0$ has a floating label but no tick on the axis, unlike $\tfrac{1}{4}$ and $\tfrac{1}{2}$. Fix: add the tick label or leave the dashed line out.
- [Minor] Figure `sovitus` (`fig-4-390`): "simuloitu" is stated only in the paragraph, not in the figure; the y-axis label "pulssia / 10 s" and the tick numbers differ slightly in type from the other labels. Fix: add "simuloitu aineisto" to the figure; unify the label.
- [Minor] Exercises (`open-exercises-L2-1280-6`, `open-exercises-1280-3`): the unit beside the answer field is plain "1/s" while the text and the answer chip use a stacked $\tfrac{1}{\text{s}}$; the narrow background table leaves a wide empty area beside it. Fix: one unit form; let the table share the row or fill the width.

Good: `ydin` figure (`fig-2-390`), measured points vs fitted curve in `sovitus`, task figures `pa-points` and `aktiivisuus` (`fig-5-390`, `fig-12-390`) are legible with units on the axes; example reasonableness block is clear (`example-390-2`).

## fy8-14 Säteily lääketieteessä ja teknologiassa
**Verdict: PASS** (no Critical or Major finding seen). The packet shows the exercise set as draft/stale; its captures were sampled only, see below.

Findings (all Minor):
- [Minor] Figure `rontgen` (`fig-2-390`): the tube shows no label for the cathode or anode although the text builds on them; "luu" labels only the right-hand bone, the left one is unlabelled. Fix: add "$\text{katodi}$" and "$\text{anodi}$"; label both bones or use a plural.
- [Minor] Figure `sadehoito` (`fig-4-390`): the leader of "terve kudos 0,40 Gy" ends inside the area where beams overlap, so it can be read as the tumour region; the dose values are not stated as illustrative. Fix: point the leader at tissue outside the crossing and add "esimerkki" to the figure or its description.
- [Minor] Figure `kontrasti` (`fig-6-390`, `theory-1280-5`): red (pehmytkudos) and brown (luu) curves are close in hue; the direct labels save it, but colour-blind contrast is weak. Fix: a clearly different second hue or dashed line style.
- [Minor] Section "Säteily usean kerroksen läpi" (`theory-1280-5`): the paragraph after the formula packs four symbols with stacked sub- and superscripts ($d_{1/2}^{\text{kudos}}$ etc.) in about 130 words; hard to scan. Fix: put the two definitions of $n_\text{kudos}$ and $n_\text{luu}$ in a display block, shorter indices.
- [Minor] Example stages 5 and 7 (`example-390-2`): exponents such as $2^{4{,}198-2{,}353}$ and $2^{n_\text{B}-n_\text{A}}$ are very small at 390 px. Fix: put the exponent on its own row.
- [Minor] Simulation (`sim-390`): the y-axis tick "$-15$" of the result image touches the detector ring.

Good: hero and `pet`/`mittari` figures (`fig-1`, `fig-3`, `fig-5`) are clear schematics, marked "ei mittakaavassa"; the annihilation derivation (`theory-1280-5`) is laid out as display chains, in the right order.

## Scores (dimensions 7–10)
| | fy8-3 | fy8-9 | fy8-14 |
|---|---|---|---|
| 7 Illustrations | 4: clean palette, small label ambiguities in `bohr` and `spectrum` | 4: clear graphs, points vs fit separated, minor label gaps | 4: good schematics, weak colour pair and missing electrode labels |
| 8 Typography | 4: aligned chains, five-digit intermediates | 4: one cramped inline chain | 3.5: dense indices and tiny exponents |
| 9 Finnish | 4: fluent, glossary terms used | 4: one ungrammatical clause | 4: fluent, one overloaded paragraph |
| 10 Accessibility | 4: alt text and descriptions given | 4: same | 4: same, task figures describe values without the answer |

## Not opened at full size
All inquiry stage captures (`stage-*`, `exp-koe-*`), contact sheets, `lab-1280`, `open-ennusta`, `open-tarkista`, `open-exit` and `top-*` in all three; exercise captures: fy8-3 only `open-exercises-L2-1280-3`; fy8-9 only `open-exercises-L2-1280-6` and `open-exercises-1280-3`; fy8-14 none (the exercise set was not judged here, so statements about it are limited to what the lesson page shows). The fy8-3 hero was seen via `fig-1-390` and `intro-1280`; fy8-14 `theory-1280-1..3`, `6`, `intro` and `lab` not opened. A PASS here covers only what was opened; the unopened captures could hold findings.
