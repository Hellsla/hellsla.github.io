VERDICT: PASS
CONTENT-HASH: 7cbfe68258311b7d

Audit (en translation of fy6-3). No Critical, no Major. 0 Critical / 0 Major / 5 Minor.

## Blocking
(none)

## Polish
1. Minor — inquiry.json `hook` — the hook states "The conductors of the extension cord are thick copper, the wire of the toaster is thin nichrome" before the question "What property ... and what does this property depend on?", so the answer's factors (material, thickness) are handed over. Fix: keep the observation (cool cord, glowing wire) and leave the materials and thicknesses for the reflection to find.
2. Minor — `koe-4` is `optional` and not in `johtopaatos` `after`/criteria, so the dependence on cross-sectional area (a goal: "calculate the resistance ... from ... cross-sectional area") is never tested by the core path; it is only argued in prose ("two wires side by side"). Fix: make koe-4 core, or add one criterion on area to the conclusion.
3. Minor — `ennuste-1` option 4 "The current stays the same, because the lamp uses up the current anyway" — "stays the same" and "uses up" contradict each other, so the option is a muddled misconception. Fix: "The current is smaller after the lamp, because the lamp uses up some of it" tied to a different prediction, or split the claim.
4. Minor — lesson.md "Where resistance comes from" (about 150 words) and the first "Key idea" paragraph (about 130) exceed the 120-word rule. Fix: split each at the collision/geometry sentence.
5. Minor — translation labels: `names.A` "wire area" (should be "cross-sectional area"); formula label "voltage drop in a conductor :: U = R I" names Ohm's law as a voltage drop, and the worked example's "Reasonableness" stage embeds a display `aligned` block inside a sentence ("...$$ , so $12\,\Omega$ needs..."), which breaks the reading line. Fix: relabel; put the one-metre calculation on its own row.

## Checked
- Learning path from fy6-2 prerequisites to the slot's goals (R=U:I, characteristic curve, resistivity); opening question answered by lesson and reflect.
- Predictions committed before evidence; each option's feedback cites model values and repairs the idea; lamp values (0.182 A, 0.250 A, 8.3 and 12.0 ohm) recomputed from the model formula, they agree.
- Controlled variables: koe-1..4 lock the right parameters and vary one.
- `virhe` tangent value 27 ohm recomputed from the model (dU/dI is about 26.7 ohm), correct.
- Worked example has seven stages; solutions follow the 7-point form; exit ticket tests the core relations.
- Phone usability, figure legibility and the 1280 px layout NOT assessed: the packet has no screenshots and check_lesson.py had not been run.

## Scores
- Dim 2 (learning design): 4 — sound predict-test-explain cycle; area dependence thin on the core path.
- Dim 3 (lesson form): 4 — staged example and figures; two over-long paragraphs; figures not verified.
- Dim 4 (exercises, checks, exit ticket): 4 — misconception-based distractors, hints and mistake feedback; one muddled distractor.
- Dim 5 (language): 4 — natural English, minor label slips.
- Dim 6 (phone usability): not assessable from the packet (no captures); provisional 3.
