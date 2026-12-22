VERDICT: PASS
CONTENT-HASH: 4a4ce5577d9fa5d3

## Blocking

## Polish
- inquiry.json `ennuste-1` — the stem gives the one-loop frequency and asks for the two-loop one, so a student can answer from v = fλ alone. That is a legitimate argument, but the prediction does not expose the misconception that any stronger shaking gives a strong wave (the fourth option does). Fix: also ask for the frequency in between, or make the 150 Hz case a "will it be strong?" item.
- inquiry.json `koe-1`/`koe-2` — the two experiments vary only f. The lesson goal "shorter or tighter string sounds higher" (opening question, `tarkistus-3`) is never investigated, though the sim has L and v sliders. Fix: make optional `koe-3` (or a new one) vary L and record the shift of f_1.
- inquiry.json `koe-1` and sim readout — at 50 Hz off resonance the readout says "Nodes 1, antinodes 1" for A = 1.0 mm, which is a forced wobble and not a standing wave. Fix: one sentence in `howto`, or have the readout say "no clear standing wave" below a threshold.
- lesson.md "Natural frequencies" — "largely cancel each other" over round trips is asserted without a figure. Acceptable at this level; an optional one-line cross-reference to the superposition chapter would help.
- inquiry.json `siirto` — the answer 170 Hz is exactly 3x the fundamental. The mistake 113 Hz bundles two different slips in one feedback. Fix: split it, or word the feedback to ask which of the two it was.

## Checked
- Path: hook (skipping rope) → recap → two predictions → experiments → theory → example → exercises → checks. It matches the prerequisites fy5-12, and the hook's question is answered by the conclusion and `pohdi`.
- Predictions: both are argued before the evidence. Each option's feedback cites the model values, and it is gated by the reveal after the experiment (`min` 3). Experiment 2 can refute the 200 Hz option, since the sim returns only about 1.0 mm there.
- Variable control: locked tila, L and v. Only f is varied, and the nodes/λ columns support the conclusion.
- Sim: the model is not circular. The resonances emerge from sin(kL) and cos(kL), and the box text says "values of the model, not measurements". Controls and readout are usable at 390 and 1280 px.
- Figures: hero, superposition, nodes, string and tubes are legible at 390 px and carry meaning (the incident, reflected and sum curves are labelled and not distinguished by colour alone). The distractor option figures in tarkistus-1 are clear, each with one error.
- Example: seven stages, one step each, with a reasonableness check. It differs from the tube-based exercises and the didgeridoo transfer task.
- The common-misconception section (λ₁ = L; closed tube f₂ = 2f₁) matches the distractors and the feedback, which repairs and does not just restate.
- Exit ticket: the nodes count and flute-versus-clarinet test the core ideas.
- Workload: about an hour (2 core predictions, 2 experiments, 1 optional); the optional items are marked correctly.
- Not judged: the exercise set and the Finnish text, because the packet carries only the English version.
