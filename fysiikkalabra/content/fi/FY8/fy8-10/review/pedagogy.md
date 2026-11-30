VERDICT: PASS
CONTENT-HASH: 7084ccb626c436ab

## Blocking
(none)

## Polish
- inquiry.json ennuste-2 (helium vai litium) — a student has no basis to argue before the evidence: helium-4's tightness is not taught before the prediction. The hook and `kertaus` do not prepare it. Fix: have the prompt name the alpha particle's stability (its alpha decay is already known from fy8-9), or keep it as an explicitly open guess.
- lesson.md "Atomimassat beetahajoamisessa" — the beta plus/minus bookkeeping with 2m_e goes beyond the slot's "reaktioenergia massoista" and adds load to an hour's lesson, with no task in the lesson's own flow using it. Fix: move it behind a closed box or a short remark.
- exit-ticket.json question 2 — "kun ytimen massana on atomin massa" is hard to parse. Fix: "Miksi massavajeen laskussa käytetään vetyatomin massaa eikä protonin massaa, kun ytimen massa saadaan atomimassasta?"
- lesson.md hero and "Massa ja energia" — the hero's alt text and the gamma photons give away that the energy was released as radiation before the student has committed to the hook's question. The hook is still answered only by the student, so this is minor. Fix: leave the photons out of the aria-label or soften it.
- inquiry.json ennuste-1 feedback — "Mallin arvot" is used well, but the correct option's feedback gives the uranium value in full where one comparison would be enough. Fix: shorten it to the two decisive values.

## Checked
- Path: the prerequisites (alpha decay, eV) are retrieved in `kertaus`; the hook's question is answered only after the experiments (reflect revisits it); the goals (massavaje, E_B, Q) are covered and little else.
- Predictions can be refuted: koe-1 and koe-2 list ten nuclei, and the reveal comes after at least 3 readings. The model's values emerge from the AME2020 table and the plotted curve, not from one formula.
- Variable control: only the nucleus varies, and nothing needs locking. The conclusion `explain` has observable criteria (the shape, helium-4's exception, total versus per-nucleon energy) and calls the numbers model values.
- Worked example: seven stages, symbolic before substitution, with a reasonableness check. It differs from the exercises' nuclei. Solutions follow the 7-step form (`siirto` checked by hand: 3734 is the Po minus Pb difference, so the mistake feedback is right).
- Option feedback repairs the misconception: direction of E_B (stored energy versus released), a double c^2 in Etsi virhe, and fission versus fusion in the graph check.
- Figures: the graph and bar charts have labelled, truncated axes and are legible at 390 px. The answer to the check-2 figure is not in its description, and the theory graph with the fission/fusion arrows comes after the investigation.
- Exit ticket tests the core idea (E_B/A versus E_B; why the hydrogen atom is used).
- Finnish: terms match the glossary and numbers carry LaTeX units. Phone captures show nothing clipped.
- Workload: the core path has two predictions, two experiments, one conclusion and two checks, and the rest is optional. It fits one lesson.
