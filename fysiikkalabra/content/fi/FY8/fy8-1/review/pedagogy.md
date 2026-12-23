VERDICT: PASS
CONTENT-HASH: 5917c15ffaa7284e

## Blocking

## Polish
- inquiry.json (koe-2, ennuste-2) vs lesson.md Esimerkki — the worked example (405 nm, Na, 0,78 eV) repeats the koe-2 data and the figure value that the student has just measured; the example then confirms a known number. Fix: use another metal or wavelength (e.g. magnesium at 300 nm).
- sim / koe-1–3 — the simulation shows E and E_k,max straight from the formulas, and n is a fixed 0,4·I; the experiments mostly confirm the program's arithmetic, not an emergent result. The `model` box says so and the tables are honest, so not blocking; if a later round adds anything, let n come from random hits (a count with noise) so that "twice as many" has to be read from data.
- lesson.md "Ydinajatus" — W is given in eV before the eV is introduced ("esitellään luvun lopussa"). Move the Elektronivoltti subsection before the Planck paragraph or add a one-clause gloss at first use.
- inquiry.json workload — two predictions, three experiments (one with its own numeric task), a conclusion, reflect, example, transfer, exercises and three checks is at the upper end of one lesson; the core path (ennuste-1, koe-1, koe-2, conclusion) is already optional-marked well; consider making koe-3's guess-first line a separate optional step.
- lesson.md Pysähdy 1 — the "area of one atom" wave-model estimate is a strong argument (1,9 h) but its assumption is a modelling choice; one clause saying that the exact area does not matter (even ×10^6 gives seconds only at much brighter light, not immediate) would pre-empt a sharp student's objection.

## Checked
- Path: hook (no answer given) → optional retrieval → two committed predictions with misconception-repairing feedback → sim with locked/varied parameters → theory → example → transfer → checks. Slot goals (quantisation, photon, photoelectric effect, E = hf) covered, nothing extra.
- Predictions are refutable: koe-1 and koe-2 give 0 electrons at any I, and 8→16 electrons with unchanged 0,78 eV; wrong options have distinct, specific feedback.
- koe-3 gives data for threshold and Ek vs λ; the numeric task reads the table and then checks by calculation; hints progress sensibly.
- Four figures sit right after the paragraphs they explain; descriptions give the data without the answer; sim captures (390 and 1280 px) are legible, readouts in LaTeX, text behind Käyttöohje/Mallin oletukset/Laskennan selitys.
- Worked example has seven stages, one step each, symbolic before numeric, with a reasonableness check.
- Etsi virhe and the transfer task (photomultiplier) have real common-mistake feedback; tarkistus-1 distractors are misconception-based (power vs photon energy).
- Exit ticket tests the core idea (photon energy vs brightness) and the model answers are complete.
- Finnish and terms agree with the glossary; safety note on UV-C is present.
- Wide layout: sim beside the experiments, one reading column; no clipping at 390 px.
