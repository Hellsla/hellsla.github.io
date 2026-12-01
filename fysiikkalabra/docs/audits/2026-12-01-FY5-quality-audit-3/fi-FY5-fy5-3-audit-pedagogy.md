VERDICT: PASS
CONTENT-HASH: eb9ef072c678baf2

## Blocking
(none)

## Polish
- inquiry.json `kertaus` (and `prior`) — the retrieval item asks only for the circumference 2πr, which the lesson never needs as prior knowledge. The prior that the lesson depends on is Newton's first law and "acceleration = change of velocity", and the opening question is about the direction after the release. Ask the retrieval through the carousel: "Jos Ainoon ei vaikuta voimaa vaakasuunnassa, miten hänen liikkeensä jatkuu?" (Minor)
- inquiry.json `koe-2` — the experiment only reproduces v = 2πr/T computed by the sim, so it confirms the arithmetic. It works as a check of the ratio but cannot refute the prediction by itself. Have the student also compare the arrow lengths against the s/t they read, which the intro half does, and put it in the model answer. (Minor)
- exit-ticket.json — both questions are calculation and ratio. The lesson's central idea (the velocity changes although the speed is constant; the release leaves along the tangent) is not tested in the ticket. Replace one question with "Kiekko kiertää tappia, naru katkeaa. Mihin suuntaan se lähtee ja miksi?" (Minor)
- inquiry.json `hook` — "Kun Ainon ote lipsahtaa, hän putoaa hiekalle" is a person falling with ground friction and gravity, not a clean release. The lesson then answers with the ice puck, which makes the transfer back to Aino in `pohdi` (optional) the only place the hook is closed. Make `pohdi` non-optional or close the hook in the conclusion. (Minor)

## Checked
- Path: the prerequisites suffice; the hook question (why faster at the rim, which way he leaves) is answered by ennuste-1/koe-1, ennuste-2/koe-2 and the Kaava section. Scope stays at v = 2πr/T, no angular quantities, no a_n.
- Predictions: two, committed before the evidence, each wrong option has its own repair feedback (radial, curve, between, equal, squared); the feedback is not a restatement of the answer.
- Experiments: koe-1 varies the cut position and radius with T locked and can refute the "radial" and "curve" predictions (α = 90° independent of position); koe-3 is optional. Workload is about one lesson.
- Worked example: seven stages, symbolic first, unit conversions, sig-fig reason, reasonableness (104 km/h); does not repeat an exercise.
- Calculations verified: example 28,9 m/s; virhe 13 and 6,6 m/s; siirto 29,9 km/s and its two mistake values; grinder 72,0 m/s.
- Finnish: case after number+unit ("$4{,}0\,\text{s}$:ssa") correct; glossary terms used consistently.
- Explain criteria (tarkistus-3, johtopäätös) are observable and match the questions.
- Not opened: figure captures (no shots in this packet); figures judged by aria-label only.

## Scores
- 2 Conceptual clarity: 5. Speed versus velocity, tangent release and "no outward force" are each stated and repaired.
- 3 Pedagogical effectiveness: 4. Strong prediction/evidence loop; retrieval and exit ticket miss the core idea.
- 4 Exercise quality (in-lesson tasks): 4. Good distractors and mistake values; exercises set not judged here.
- 5 YO readiness: 4. Unit conversion, d versus r and a real-world Earth transfer; little graph or data interpretation.
- 6 Experimental reasoning: 4. Variable control is good; koe-2 is largely formula confirmation.
All findings are Minor; no Critical or Major.
