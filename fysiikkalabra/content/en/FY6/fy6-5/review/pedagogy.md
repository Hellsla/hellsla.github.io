VERDICT: PASS
CONTENT-HASH: 717581791b04f4d7

## Blocking
(none)

## Polish
- lesson.md "Worked example" — its numbers (12 V, 20 Ω, 60/30 Ω) give the same results as the inquiry circuit (I1 = 0.30 A, V_B = 6.0 V, 0.20 A, 0.10 A), so a student can think it is the same task again — change U or R1 so that the results differ (for example 15 V, R1 = 30 Ω).
- inquiry.json "tarkistus-1" (Concept) — it tests that the current is the same in a series connection (prior knowledge), not the new current law at a junction or the voltage law — ask about a junction (for example, "the current of one branch is wrongly said to be used up") and keep the "resistor uses up current" distractor.
- inquiry.json "ennuste-1" — the prompt does not say that the voltage across the branches is the same, which is the key reason for the division; the student can only guess the second half of the correct option. Add "the branches are connected between the same two points" to the prompt, without the answer.
- Simulation at 1280 px (shot #39) — the red and grey lead wires cross over R2, R3 and the current labels, which clutters the picture a little; route the leads around the circuit or draw them thinner.
- inquiry.json "kertaus" and "pohdi" are optional: the opening question (what decides whether current flows through a body touching two points?) is answered only in the lesson's "A bird on a wire" section, so the core path has no point where the student states the answer. Consider an explicit reference to the question in the conclusion's model answer.

## Checked
- Learning path: the prerequisite (series and parallel connections) is enough; the slot's goals (current law, potential, potential graph, voltage law in a loop) are all covered and nothing more.
- Predictions can be refuted: koe-1 varies only R3 with U, R1 and R2 locked, and min 2 rows; koe-2 varies only the measuring point (min 3). Each wrong option's feedback repairs its misconception.
- The prediction figures (junction-q, circuit-q) show the question without the answers (currents "?", no potentials); the theory figures with the answers sit in the theory stage after the investigation.
- Simulation fits the topic: the potential meter, the zero point and the graph make the voltage law visible; the readouts are clear at 390 px and 1280 px; the optional koe-3 shows that the zero point changes potentials but not voltages.
- Worked example has seven stages, one step each; the principle is explained; the solution is symbolic before the numbers.
- Transfer task (bird, 1.92 mV) has three progressive hints and feedback for the two real unit mistakes. The error-spotting item has misconception-based distractors, and its feedback points to the current law as a check.
- Exit ticket asks for both laws with a short calculation each. The "Common misconception" section gives the correct reasoning.
- Workload is one lesson; the extras are optional. English wording is clear, and units are in LaTeX.
- Hash identical at the start and at the end (the content hash with --lang en).
- Exercises are not judged here (a separate packet).
