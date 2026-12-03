# FY8 visual and editorial audit: en, fi-easy, Sovella, Esimerkkikoe (2026-11-30)

Reviewer: visual-editorial (dimensions 7-10). Full audit of four items. Only what I saw is reported. No content file was changed.
Hashes at review: fy8-9 en 37809b21af7c6c0d; fi-easy 10e59ab40e812232 (packet values). The Sovella and koe hashes are those in their packets.

Captures not opened at full size, covered only through the packets' text and my sample: most of the stage captures at 390 px (Inquiry stages), the 1280 px exercise-level strips beyond the ones named below, all contact sheets (not opened; I used the individual captures), the sim at 390 px, exp-koe-1..3 captures.

---
## 1. fy8-9, English (content/en/FY8/fy8-9)
**Verdict: PASS (no Critical or Major finding seen).**

Opened: fig-1, fig-2, fig-3, fig-4, fig-5, fig-12 (390 px); example-390-1; theory-1280-1; lab-1280; open-exercises-L2-1280-5. Text read: lesson.md in full.

### Findings
- **Minor** — lesson.md, Key idea, paragraph "A large group of nuclei behaves regularly" and fig-2: the figure shows $N = 52$ and $N = 28$ for "the same hundred nuclei", while the text says "about half... about a quarter". Consistent, but the caption "orange: undecayed, grey: decayed" is in the figure only; evidence: capture fig-2-390. Fix: none needed; optional: say in the text that the figure is a random draw (it is already said "decayed nuclei are in random places").
- **Minor** — exercises, L2 solution (capture open-exercises-L2-1280-5), "Reasonableness" and "Answer" blocks: "Two significant figures. Check: ..." appears in the Answer block and the Reasonableness block repeats the same check ("the net count 88 is close to half the initial value, 90"). Needless repetition. Fix: keep the check in one place.
- **Minor** — same capture, Formula block: `R = R_0(1/2)^{t/T_{1/2}}` and `R(2T_{1/2}) = ...` are aligned on the first `=` only for the first row; the second row starts with `R(2T_{1/2})`, so the `=` signs sit in different columns and the next row's `=` hangs under nothing. Evidence: rows read `R = ...` / `R(2T) = R_0 (1/2)^2` / `= R_0/4,`. Fix: align on `=` (single `aligned` with `&=`).
- **Minor** — lab-1280, simulation readout: "Time $t = 0\,\text{s}$, that is, $t : T_{1/2} = 0.00$" and the Setup/Record buttons: the Record button looks greyed (disabled) before a setup; reasonable, but the grey-green contrast is low. Fix: check contrast of the disabled state (teacher-approved decimal point in a sim canvas is not a finding).
- **Minor** — figure descriptions: the fig-5 and fig-12 descriptions in the "figures the tasks show" list are in Finnish in the English packet (`fy8-9/pa-points`, `aktiivisuus`, `pick-*`). If the English page shows these as alt text, they are untranslated. I could not see the alt text rendered; verify. Fix: English alt text for task figures.
- Terminology: half-life, activity, decay constant, decay law match the glossary senses; "Stop and think", "Key idea", "Common misconception" headings are consistent. No mechanical AI phrasing noticed.

Layout difference from Finnish: the 1280 px theory page puts photo and ydin figure beside their paragraphs; the "Miksi" box is narrower than the text column (also in fi-easy). Figure labels are identical LaTeX.

---
## 2. fy8-9, Selkeä suomi (content/fi-easy/FY8/fy8-9)
**Verdict: PASS with Minor findings (S2 term explanations are the main gap).**

Opened: fig-1, fig-3, fig-4 (390 px), intro-1280, theory-1280-3. Text read: lesson.md in full, meta.json key_concepts.

### Findings
- **Minor** — lesson.md, "Hajoamisvakio ja aktiivisuus": "luonnollisen eksponenttifunktion avulla" and "$\ln 2$" are used with no plain explanation; an S2 student meets `e` and `ln` unexplained (NOTES.md §12: a difficult word explained where it first appears). Evidence: "Hajoamislain voi kirjoittaa myös luonnollisen eksponenttifunktion avulla". Fix: one sentence, e.g. "$\ln 2$ on luonnollinen logaritmi luvusta $2$, noin $0{,}693$; sen arvon laskin antaa."
- **Minor** — same chapter, "Aktiivisuus": "verrannollinen", "ionisoivista hiukkasista ja fotoneista", "taustasäteily" are used without a plain gloss (only "taustasäteily" is bold). "Isotooppi" and "sovitus" are explained well. Fix: short gloss for "verrannollinen" (kaksinkertainen määrä, kaksinkertainen aktiivisuus) and "fotoni".
- **Minor** — meta.json key_concepts: four concepts given, in plain sentences, within the 3-5 rule. The explanation of "hajoamisvakio" ("Sen suuruus saadaan puoliintumisajasta") does not say how; acceptable, optional: add "$\lambda = \ln 2 / T_{1/2}$".
- **Minor** — theory-1280-3: the inline fractions `\tfrac{0{,}693}{6{,}01 \cdot 3600\,\text{s}}` and `T_{1/2} = \tfrac{\ln 2}{C}` render very small (denominators about 8 px). For S2 readers a display line would read better. Fix: put the technetium calculation on its own display row.
- **Minor** — intro-1280 (also en): the opening illustration shows an open-topped lead container with the vial visible; description mentions "paksuseinäinen lyijysuoja". Not misleading; the Geiger probe is not connected to anything specific. For science: confirm that a source vial in an open lead pot is an acceptable depiction.

Editorial: the sentences are short, one idea each, the instructions are numbered, no childish or padded tone seen. "kuten pitää" (Järkevyys) is slightly colloquial; fine.
Figures: identical to the Finnish version, labels "pulssia / 10 s" translated; legible at 390 px; data points distinct from the fit line; the baseline B dashed.

---
## 3. FY8-sovella (Sovella itsenäisesti)
**Verdict: PASS (no Critical or Major finding seen).**

Opened: fig-1, fig-2, fig-3 (390 px), page-390-1, page-390-12, page-1280-2, page-1280-20, page-1280-38. Text read: tasks.json s1-s2 and parts of the rest, solutions headings and the s3-inv/lin figure inventory.

### Findings
- **Minor** — page-390-12: the line "Pisteytä oma vastauksesi · enintään 15 p" wraps so that the lone "p" is on a second line (the same strip). Fix: non-breaking space between the number and "p" in the shared component.
- **Minor** — page-1280-2: the answer area reads "Mallivastaus" twice in a row (the closed-box summary and the heading inside it). Evidence: "▼ Mallivastaus" followed by "Mallivastaus". Fix: drop the inner heading (shared component).
- **Minor** — page-1280-20, solution of s3: `\mu\text{Sv}` appears to render with an italic mu ("3,0 µSv/h"); SI units must be upright. I could not confirm from the source; check the TeX and use an upright `\text{µSv/h}`.
- **Minor** — fig-2 (fy8-s3-inv): the dashed reference line `R ~ 1/r^2` is drawn through the origin with a slope that is not tied to any point; it is labelled, and data points are markers, so it is acceptable, but the reader is not told it is only a guide. Fix: say "ohjeviiva" in the description or label.
- Figures: fig-1 (energy levels, three lines with the values 0, 1,97, 4,19 eV, labelled) is clear; fig-3 (R^-1/2 against r, extrapolation dashed to (-1,3; 0), points marked, axes with units) is a good graph.
- Layout: at 1280 px the single reading column leaves the right side empty; this is the standing design (one reading column), not a finding.
- Language: task texts are fluent, situation first and the question last, units in LaTeX with the case ending ("$200\,\text{km}$:n", "$110\,\text{s}$:ssa"). No plain-text numbers with units were seen in the parts I read.

---
## 4. FY8-koe (Esimerkkikoe)
**Verdict: PASS (no Critical or Major finding seen).**

Opened: fig-1, fig-2, fig-3, fig-4 (390 px), top-390, stage-osa-1-390-3. Text read: the headings of tasks and solutions and the figure inventory; I did not read every task text.

### Findings
- **Minor** — fig-1 (photoelectric graph, $U_\text{s}$ against $f$): the line is drawn only from about $6{,}5 \cdot 10^{14}\,\text{Hz}$ to $10 \cdot 10^{14}\,\text{Hz}$ while the axis runs from 0, and the plot shows only four points with no extrapolation to the axis, which is fine; but the subscript "s" here and "k" in fig-2 ($U_\text{k}$) name different quantities (stopping vs threshold voltage) with the same y-axis style. Fix: none needed if the tasks name them; add the name to the figure descriptions.
- **Minor** — fig-4: the axis label "$\ln(R/\text{s}^{-1})$" is correct but unusual to read; "$R$" in the task is in $1/\text{s}$. Fix: keep, or write $\ln(R/(1/\text{s}))$.
- **Minor** — fig-3: the guide "N = 400" and "3,2 min" are placed well, data markers distinct from the curve; error bars absent, acceptable for a counting graph (the task is about decay, not uncertainty).
- **Minor** — top-390: the intro paragraph is long (about 85 words) with the constants set inline in one run; at 390 px it is dense. Fix: put the constants in a short list or table under the intro (shared structure, teacher decision).
- Stage-osa-1-390-3: multiple-choice cards are large, readable, one per row; the correct options are marked in the capture because the review captures open the answers. Units in LaTeX, "$\approx$" used consistently.
- Figures fy8-k2, k3, k6 are graphs with units on the axes, markers vs fitted line, extrapolation dashed (k2: "ekstrapolointi" labelled). Good.

---
## Scores (dimensions 7-10)

| Item | 7 Illustrations | 8 Typography | 9 Language | 10 Accessibility |
|---|---|---|---|---|
| fy8-9 en | 5 (figures clear, graphs with units, data and model distinct) | 4 (one misaligned `=` row in an exercise solution) | 4 (fluent; the repeated check in a solution) | 4 (task-figure alt text possibly untranslated; not verified) |
| fy8-9 fi-easy | 5 (same figures, translated labels) | 4 (small inline fractions) | 4 (clear; a few S2 words unexplained) | 4 (as en) |
| FY8-sovella | 5 (three clean figures) | 4 (possible italic micro prefix) | 5 (fluent, situation then question) | 4 (orphan "p" on a phone; duplicate heading) |
| FY8-koe | 5 (four graphs correct) | 4 (small-fraction and axis-label points) | 5 (not fully read; what I read is fluent) | 4 (dense intro at 390 px) |
