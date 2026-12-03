VERDICT: PASS
CONTENT-HASH: 2d8bc437a6bc72e9

Audit (Sovella itsenäisesti FY6, fi). 0 Critical / 2 Major / 6 Minor.

## Blocking
(none)

## Polish
1. Major — coverage: tasks.json has four tasks (battery, circuit, field, capacitor). Nothing demands independent application of semiconductors/diode/LED/solar cell, battery charging, or resistivity, all central contents (fy6-9, fy6-14); docs/coverage/FY6.md lists "Aukot" only for graph construction and has no content-area view, so this gap is invisible there. Fix: add one task (e.g. an LED/diode characteristic read from a table, with a series resistor and a battery-charging or solar-cell source), or state in the intro/coverage which contents the module-end tasks deliberately leave to the chapters.
2. Major — docs/coverage/FY6.md "Aukot": the one open gap ("kuvaajan laatiminen aineistosta: ohut näyttö: 2 p") is only partly closed: fy6-s1 a) is the single place where the student builds a graph (4 p, 3 on axes/points/fit). Fix: add a data-to-graph part to another task (fy6-s3 or s2 with a measured series), so one task is not the only evidence.
3. Minor — tasks.json fy6-s1 text: "jännite näytti laskevan hitaasti ... Tätä ... kutsutaan ryömimiseksi. Se ei ole sama asia kuin varauksenkuljettajien ajautumisnopeus johtimessa." The scenario diagnoses the d-part error source before the question and the drift-velocity disclaimer is noise for this task. Fix: give the repeat reading only and let part d find the cause; drop the disclaimer from text and solutions.
4. Minor — fy6-s2 text "Oleta lamppujen resistanssit vakioiksi" and "kaapeli kestää pitkäaikaisesti enintään $4{,}0\,\text{A}$ virran" — the first hands over the modelling decision; the second needs genitive: "enintään $4{,}0\,\text{A}$:n virran". Fix both.
5. Minor — fy6-s2 c) criterion 4 ("rinnankytketyt lamput eivät ole täysin toisistaan riippumattomia") and fy6-s3 c) criterion 4 repeat/exceed what the question asks; s2 c) text does not ask for it, s3 c) duplicates criterion 3 ("energia ei häviä, vaan siirtyy ilmaan"). Fix: ask for it in the question, or merge the criteria.
6. Minor — fy6-s2 d) packs five demands in 4 p ("virta … suojaus … sulakkeen valinta … lamppujen jännite"); "Laske myös lamppujen jännite" is a tacked-on sub-question. Fix: move the lamp voltage to its own part or into the reasonableness check.
7. Minor — fy6-s3 d) conclusion argues spreading by comparing the repulsion with the weight (0,8-fold), while a) discarded the weight as negligible; a sideways acceleration $3{,}2\cdot10^{-9}\,\text{N} : 4{,}0\cdot10^{-10}\,\text{kg} \approx 8\,\text{m/s}^2$ over the flight would show it. Fix: criterion on the lateral acceleration.
8. Minor — fy6-s4 a–c are three single-formula steps (3+4+3 p) with the concept named in the text ("energia ... kondensaattoriin"); only d) is open. Also "Oppilas" in a lukio task (use "opiskelija"). Fix: make b or c a choice-of-model step.

## Checked
- Four contexts differ in kind (data/graph, circuit with fuse, field and energy, capacitor and safety); each has four parts of rising demand, 14–16 p.
- Recomputed: s1 fit (E 4,6 V, R_s 1,2 ohm, residuals at most 0,02 V), s2 (2,5 A, 16,7 W, 4,3 A), s3 (13,4 m/s, 3,2 nN), s4 (14,85 J, 6,86 J, 26,4 A).
- Solutions follow the 7-step form and include real common mistakes.
- Workload about 20–30 min per task; fits a 2 op course.
- Packet scope list is cut at seven contents; not a content fault.

## Scores
- Task independence/authenticity: 4 — authentic, mostly unnamed models; s1/s4 partly scaffolded.
- Rubric fairness: 4 — specific; two criteria not asked by their question.
- Solutions: 5 — complete, symbolic first, real errors.
- Variety/workload: 4.
- Coverage vs docs/coverage: 3 — semiconductors, charging, resistivity unassessed.
