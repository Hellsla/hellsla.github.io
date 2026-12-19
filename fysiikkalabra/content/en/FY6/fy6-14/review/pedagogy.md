VERDICT: PASS
CONTENT-HASH: dd2cd9568ecf251c

## Blocking
(none)

## Polish
- assets/sims/fy6/fy6-14 legend (sim-390 capture) — the line "Orange rectangle: power of the solar cell" is shown while the LED circuit is selected, where no rectangle exists — show each legend line only for its circuit.
- inquiry.json tarkistus-3 model — "$(4.5 - 2.0) : 1\,\Omega$" with the 1 ohm for battery plus wires is an assumed value; add "for example" or "assume" so a student does not read it as a measured fact (the lesson text itself is fine).
- inquiry.json tarkistus-3 criterion 2 — says "only the internal resistance ... limited the current", while the model answer now adds that the extra voltage is across them; consider one phrase in the criterion ("the extra voltage was across them") so the rewording is also assessed.
- lesson.md hook — "does not deliver $1.2\,\text{W}$ at any load" half-discloses the maximum-power idea before prediction 2; harmless, since the student still has to find where the maximum lies.

## Checked
- Round-2 changes: the line 107 rewording (no resistor to take the extra voltage; the battery's internal resistance and the wires limit the current) is more accurate than "almost the whole 4.5 V across the LED", and it matches the tarkistus-3 model and the fi/fi-easy versions. No new jump for the student.
- Sim arrowheads (before/after composite, sim-390 and sim-1280 captures): now full colour size with a white edge outside; current direction is readable at 360 and 1280 px. Drawing only, with no change to the pedagogy.
- Learning path: the hook, a prediction with a justification before each experiment, five experiments with locked variables, a conclusion tied to the tables, then theory, a staged example, find-the-error, a transfer task, exercises, checks and the exit ticket. The opening question is answered by experiments 1 and 2 and the theory. The scope matches the slot (semiconductors as components, solar cell as thematic study) and no more.
- The predictions can be refuted: the wrong options (Ohm-like doubling, constant current, maximum at short circuit) are refuted by the tables. Each option's feedback names the misconception and the model value.
- The worked example has six stages, one step each, and the reasonableness check includes a 220 ohm resistor. The common-misconception section matches the find-the-error distractors.
- Figures: the legible 390 px captures of the circuit, characteristic and power graphs have descriptions that give the data without the answer. tarkistus-2 uses a figure that is needed to answer.
- Tarkista: the concept check has real misconception distractors. The exit ticket tests the core ideas (the reverse direction, why Isc·Uoc is not the power).
- Workload is about one lesson: experiment 5 and the third check are optional.
- Wide layout (1280 px captures): the simulation sits beside the experiments, with no clipping.
- Exercises are not judged here (separate review).
