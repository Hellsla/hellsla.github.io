VERDICT: PASS
CONTENT-HASH: 99e564128dd3d80c

## Blocking
(none)

## Polish
- inquiry.json `siirto` unit `"kertaa"` — a Finnish word in the English lesson — use "times" (or "charges") in the en version.
- lesson.md "Energy in charging" — the 7.6 Wh stored is not derivable from the text (it needs the mean source voltage 3.8 V, i.e. (3.40 + 4.20) V : 2) — add one clause so a student can check 2.0 Ah · 3.8 V = 7.6 Wh.
- lesson.md formula block — `W = UQ` carries the MAFY name "work done by an electric field", which is confusing for battery energy beside "W = energy" — keep only if the MAFY rule requires it; otherwise explain in the line below.
- inquiry.json `ennuste-2` feedback "emf $E$" (also in lesson.md pysahdy) — the glossary term is source voltage (lähdejännite); use it consistently.
- inquiry.json `ennuste-2` is answerable by reasoning from prediction 1, so it adds little as a second prediction. It still works, because experiment 2 can refute options 1, 2 and 4, so it is fine to keep. Experiment 3 is optional, which is right for the workload.

## Checked
- Path: prior fy6-8 (E, R_s, voltage law) is used in the Pohdinta retrieval and the theory. The goals (capacity Ah/Wh, charging circuit, thematic energy storage) are covered and nothing extra is taught.
- The opening question (why the last percent is slow) is not answered before commitment. Prediction 1 gates it, and the feedback after commitment cites model values and the evidence.
- I recomputed the model's numbers (E 3.40→4.17 V, I 2.2→0.66 A at 1.5 h, 7.6/9.0 Wh, −0.88 A at 3.6 V and 80 %); they match the text, feedback and model answer.
- Both predictions can be refuted: experiment 1 gives three or more durations with the others locked, and experiment 2 varies only U_ch around 4.04 V. The simulation moves sensibly (390 and 1280 px captures: readout, graph and the three closed boxes are clear and not clipped).
- The text states the model's simplifications at the point of use (linear E, constant-voltage charger, real CC/CV charging). The numbers are called model values.
- Distractors are misconception-based: charge accumulates, an internal resistance that grows, comparing mAh, leaving E out, series versus parallel. Each has its own repairing feedback.
- The worked example has seven stages with one step each, and the reasonableness check is meaningful (16.8 A without E). Siirto differs from the example, has three progressive hints, and its mistake values (2.5, 2.4, 1.75) check out.
- The explain tasks have observable criteria that match their prompts. The exit ticket tests the core idea (Ah→C, difference between disposable and rechargeable batteries, energy).
- The potential graph and the circuit figures are legible at 390 px and their descriptions carry the data. The workload fits roughly an hour.
