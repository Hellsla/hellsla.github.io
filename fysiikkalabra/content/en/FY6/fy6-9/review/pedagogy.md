VERDICT: PASS
CONTENT-HASH: bf932acb319f5fe7

## Blocking

## Polish
- lesson.md "Formula" box (`work done by an electric field :: W = U Q`) — the label names the wrong concept for a battery's stored energy (chemical energy, nominal voltage times capacity); a student may link it to the field-work formula of fy6-12ff — rename to "energy of a battery".
- inquiry.json ennuste-1 feedback — the wrong options quote model values ("about 1.5 A after half an hour", "about 4.0 V") that experiment 1 later shows; the feedback is gated on commitment, but it could ask the student to check the value in their table. The option about growing internal resistance repairs the misconception well.
- inquiry.json koe-2 — `min` 2 allows the student to record only points on one side of 4.04 V (for example 4.2 V and 4.6 V) and then not see the reversal; the intro asks for one point below, but the check does not require it. Raise `min` to 3, or state it in the table prompt.
- inquiry.json virhe — the correct option holds display maths with a stray ": 0.40 Ω" line break, which reads clumsily on a phone; write it inline.
- sim-spec.md says "decreases exponentially", while FY6 treats this only qualitatively; keep the word out of every student-facing text (it is not in the sim text now).

## Checked
- Path: charging question, the voltage law from fy6-8 and fy6-5, then capacity, energy, charging current, losses; matches the slot's goals and no more. The opening question is answered by the "Why charging slows down" section and the conclusion.
- Predictions: both can be refuted by the model (current falls, reverses at U_ch < E); each wrong option repairs its own misconception. Experiment 2 can refute prediction 2 (negative current).
- Variable control: koe-1 varies only t, koe-2 only U_ch, koe-3 only U_ch (optional). Model simplifications are named at the point of use (steady E, no diode, real chargers differ).
- Figures: the potential graph, charging circuit and energy figures are legible at 390 px; their descriptions give the data without the answer. The numbers are consistent (2.2 A, 3.62 V, 9.0 Wh = 7.6 + 1.1 + 0.3).
- The sim at 390 px: the circuit, current graph and readouts are clear, text sits behind the named boxes, colour is paired with arrows and labels.
- Worked example: six stages, a step per stage, principle explained (sign of E in the loop), with a reasonableness check from the charger side.
- Transfer task (1.68 charges) has three progressive hints and real common-mistake values. The exit ticket tests the core (Ah to C, rechargeable battery energy).
- Workload is one lesson: three optional items (retrieval, reflect, experiment 3, third check).
- The explain criteria are observable and match the prompts.
- The hash is unchanged at the end.
