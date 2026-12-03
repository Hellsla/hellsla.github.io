VERDICT: PASS
CONTENT-HASH: 99e564128dd3d80c

## Blocking
(none)

## Polish
1. **Major (language)** inquiry.json:331 — the transfer task's unit is the Finnish `"kertaa"`, shown in the English answer field. Other English lessons use `"times"`. Fix: `"unit": "times"` (the exercise L3-01 has the same slip, exercises.json:307; that file is judged apart).
2. **Minor** inquiry.json (`lahtolippu` / exit-ticket.json) — the exit ticket tests mAh→C and disposable vs rechargeable, not the lesson's core idea (the current is driven by $U_\text{ch} - E$, charging only when $U_\text{ch} > E$). It never returns to the hook question. Fix: replace question 1 with a one-line charging-current or "does it charge?" item.
3. **Minor** inquiry.json `kertaus` — the retrieval asks $P = UI$, but the prediction depends on fy6-8 (source voltage vs terminal voltage, $U = E - R_\text{s}I$), which `prior` lists first. Fix: ask a terminal-voltage item in the same phone-charger situation.
4. **Minor** inquiry.json `ennuste-1` — the correct option is the only one naming the mechanism ("the source voltage grows") and it is the longest. It gives away the answer to the hook's open question. Fix: give the wrong options equally specific mechanisms.
5. **Minor** inquiry.json `koe-2` intro — "At what charger voltage does the current change direction?" cannot be answered from the sliders (0.1 V steps, zero at $4.04\,\text{V}$). Fix: "Between which charger voltages…? Compare with the measured $E$." Also `tarkistus-3` criterion 3 accepts "the larger voltage difference" as a reason for warming; drop that alternative.

## Checked
- Path from fy6-8: capacity → energy → loop law → loss; the goals (Ah, Wh, charging circuit) are met, nothing extra.
- Model values verified: $I = 2.2 \to 1.47 \to 0.99\,\text{A}$ at 0.5 and 1 h, $E = 4.17\,\text{V}$ and $I = 0.66\,\text{A}$ at 1.5 h, $E = 4.04\,\text{V}$ and $I = -0.88\,\text{A}$ at 80 %. The energy figure 9.0 / 7.6 / 1.1 / 0.3 Wh is consistent.
- Both predictions can be refuted by their experiments; variables are locked correctly and `min` fits. The model box says openly that a real phone charges at constant current first.
- Worked example has seven stages, one step each, correct numbers; Find the error and the transfer task have repairing feedback, and the mistake values match their stated errors.
- Workload fits one lesson (3 experiments, one optional; optional retrieval, reflection and third check).
- Figures (purku-lataus at 1280, sim at 390): legible, colour paired with labels, text beside the figure; the simulation text sits behind its three boxes; the readout fits at 390 px.
- Tarkistus 1: distractors are real misconceptions (discharge direction, $U = E$, stored charge).

## Scores
- 2 Pedagogical design: 4 — real predictions and refutable experiments; the exit ticket misses the core idea.
- 3 Language and clarity: 4 — clear English; one Finnish unit leaks (Major, item 1).
- 4 Interaction and feedback: 4 — feedback repairs misconceptions; the correct prediction option is too distinctive.
- 5 Accessibility and phone use: 4 — the sim and figures are legible at 390 px; figure descriptions are present.
- 6 Scientific/pedagogical coherence: 4 — the model limits are stated; the hook's phone case is resolved only in the optional reflection.
