VERDICT: PASS
CONTENT-HASH: da8aab373eba413c

## Blocking

(none)

## Polish

- inquiry.json `ennuste-1` prompt — "the path difference ... is half a wavelength" tells a student who remembers interference that the point is dark, so the prediction is half given. The wrong options still tempt (bullet reasoning), so this is not Blocking. Fix: give only $x_0$ and the fringe spacing $s = 2.0\,\text{mm}$ and let the student work out the path difference, or move the sentence into the justification hint.
- Simulation at 390 px (fy8-4-sim-390.png) — there are four closed boxes: "Assumptions of the model and explanation", "How to use", "Assumptions of the model" and "How the calculation works". The first looks like a duplicate of the other three. Fix: keep only the three named boxes.
- lesson.md "Common misconception", first paragraph — "the second slit would only add hits" and "the share would stay the same" are two statements with different conditions (same number sent versus same number counted). Fix: state once that, in the bullet model, the hits of the two slits add and normalising to the same N leaves the share at about the one-slit value.
- inquiry.json `siirto` (solar sail) — the key step, that reflection doubles the momentum change, is only in hint 3 and in the misconception box, and the lesson text never explains reflection. It is hard but fair thanks to the hints. Fix: add one sentence in "Photon momentum" that a reflected photon passes on $2p$.
- Workload — the sequence is long (hook, retrieval, 2 predictions, 2 experiments, explain, interpret, theory, example, error, transfer, 3 checks, exit ticket, 20 exercises). Reflect and the third check are already optional; consider making `virhe` optional as well so the lesson fits an hour.

## Checked

- Learning path: prerequisites (interference, E = hf, energy levels) are retrieved and sufficient; the opening question is answered in "One quantum at a time" and "The wave gives the probability"; the slot's goals (four photon models, Compton effect, single-quantum double slit; no de Broglie wavelength) are covered with nothing extra.
- Prediction 1 and experiment 1: 4.3 % with one slit against 0.3 % with two, so the experiment can refute the share-stays-the-same answer. Prediction 2 and experiment 2 likewise (path measured gives 4.3 %).
- Variable control: locked and varied parameters are correct in both experiments; `min` 2; the conclusion `explain` comes after both experiments, and its model answer and four observable criteria match the prompt.
- The Compton interpret task is built on competing models, and each distractor's feedback repairs its error: constant λ', and slowing in the medium.
- Figures (captures 3 and 4): the build-up and the three patterns are legible at 360 px, and colour is not used alone. The theory figure does show x0 at the dark fringe, but only after the investigation, in Teoria.
- Worked example: seven stages with one step each. The substitution, the reasonableness check and the 10^10 dimming are consistent. Checks 1–2 test the concept and a calculation, with misconception-based distractors and a wrong-unit trap.
- Exit ticket tests the core ideas (wave and particle evidence, p = h/λ).
- Simulation is understandable: model values are stated as such, the controls are few, and the text sits behind boxes.
- Finnish and the exercise set were not judged (English packet; the exercises are reviewed separately).
