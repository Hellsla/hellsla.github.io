VERDICT: PASS
CONTENT-HASH: f1df014e8dfbce81

## Blocking
(none)

## Polish
- lesson.md "Yleinen virhekäsitys" — three misconceptions in one paragraph, a dense block on a phone — split into a short list, one item each.
- inquiry.json ennuste-1 — the prompt gives no source voltage, so the student cannot reason from "same voltage across branches" before the experiment; add "haarojen yli on sama jännite" as a hint or leave it for the feedback (it is in the feedback now; acceptable, but the wording of the correct option already carries the answer's two halves).
- inquiry.json hook question "Mikä ratkaisee, kulkeeko ... virtaa" is abstract; "Miksi lintu ei saa sähköiskua?" would invite a first guess more easily.
- inquiry.json koe-1 intro — "Kumpaan haaraan kulkee suurempi virta?" repeats the prediction's own wording; fine, but a column to compute I₂+I₃ would save the student a step (the sim shows the loop sum only for voltages).
- lesson.md "Lintu johdolla" — "ei ole vertailukelpoinen" is stiff; e.g. "Ihmiseen tämä ei päde: ..."

## Checked
- Path: virtalaki, potentiaali, jännitelaki, potentiaalikuvaaja cover the slot's goals including the täsmennykset; hook (bird) is closed by the bird section, reflect and the transfer task (1,9 mV).
- Predictions are refutable: ennuste-1 by koe-1 (R3 varied, 3 values, I2+I3 vs I1), ennuste-2 by koe-2 (probe varied, nollakohta locked); wrong options each carry a repairing feedback.
- Figures junction-q and circuit-q (captures 360-390 px) show the set-up and give no values of the answer; junction-q has "?" labels, circuit-q no potentials.
- Simulation at 390 px: circuit, blue potential numbers, loop graph with red dashed probe level and readout are legible and fit; controls clear; model assumptions behind named boxes.
- Worked example is staged one step per stage, with sanity check using both laws; differs from the lesson figure values (12 V, 20/60/30 Ω).
- Etsi virhe targets the real misconception (using source voltage for a branch); the transfer task has three hints and unit-slip feedback.
- Checks: concept check tests "resistor consumes current" with misconception distractors; nollakohta numeric tests invariance of U; explain criteria are observable.
- Exit ticket tests both laws; workload fits one lesson (koe-3, reflect, check 3 optional).
- Finnish reads correctly; case after number+unit correct; glossary terms used.
