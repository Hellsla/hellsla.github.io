VERDICT: PASS
CONTENT-HASH: d5c5a49b83609eaf

## Blocking

## Polish
- inquiry.json `kertaus` — the retrieval item uses an $(s, t)$ graph with slope $\Delta t : \Delta s$, while this lesson fixes $(t, s)$ with slope $v$; a student may swap the axes. Fix: ask about the slope of a $(t, s)$ line in the Voyager situation, or name the axes as in the lesson.
- lesson.md "Kaava: Tasainen liike" — "Tämän luvun esimerkeissä kappale liikkuu positiiviseen suuntaan" contradicts the earlier Lineaarinen malli pysähdy (walker, $v = -2{,}0\,\text{m/s}$). Fix: "Sim ja esimerkki käyttävät positiivista suuntaa; negatiivinen nopeus on käsitelty edellä."
- lesson.md `kaavat` row is named *keskivauhti* while the text calls $\Delta s : \Delta t$ the signed velocity (nopeus). Keep the MAFY name, but add one half sentence in "Nopeus kuvaajasta" that in uniform motion the average velocity equals the velocity.
- inquiry.json ennuste-1 / koe-1 — the sim only computes $s_0 + vt$, so the experiments confirm arithmetic and prediction 1 (offset or curve for a uniform cart) is easy. The emergent evidence is the `aineisto` table; acceptable, but consider moving it before the conclusion so the noisy-data case is part of the investigation.
- inquiry.json hook/example — $s_0 = 119{,}0\,\text{AU}$, but the teacher's brief gives $119{,}7\,\text{AU}$; for the science reviewer to confirm.

## Checked
- Opening Voyager question is answered by the model, example and comparison; slot goals (graphical and linear model, direct proportionality, $s = vt$) are met without FY2 content.
- Predictions 1 and 2 are committed before evidence; each experiment (locked $s_0$, $v$, varied $t$, min 3) can refute its prediction; the $s : t$ versus $\Delta s : t$ contrast is exactly the target misconception.
- Option feedback names the misconception and repairs it with numbers; the wrong options are plausible, not strawmen.
- Prediction figures (captures #4–#7) are distinguishable and legible at 390 px; descriptions match the choice texts without extra answer.
- Worked example has seven stages, one step each, symbolic first, units converted, with a reasonableness check; Voyager comparison explains the Earth versus Sun caveat.
- Etsi virhe, siirto (hints, mistake values 1092 and 270 are real errors) and the three checks, including graph reading, test the concepts; exit ticket covers conversion and $s_0 \neq 0$.
- Workload fits one lesson; optional items are marked.
- Finnish and case endings ($4{,}0\,\text{m}$:stä, $45\,\text{s}$:ssa) fine; the 1280 px lab capture (#37) shows the sim beside the experiments, and 390 px captures show no clipping.
