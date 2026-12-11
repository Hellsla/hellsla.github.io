VERDICT: PASS
CONTENT-HASH: 2daeaec13777f0ad

## Blocking
(none)

## Polish
- inquiry.json ennuste-1: the correct option names its own reasoning ("sekä varaus että jännite kaksinkertaistuvat"). The student has not yet met Q ∝ U, so the option gives that away. Fix: word the options as outcomes only ("energia nelinkertaistuu") and keep the reasoning in the justify field and feedback.
- inquiry.json koe-5 (läpilyönti) is not optional, so the core path has four experiments, two predictions, an explain task and an exercise set. That is near the limit of one lesson. Consider marking koe-5 optional, or moving it to Lisää tutkittavaa. The sim's läpilyönti is the only evidence for the lesson's E_max goal, so keep it available.
- lesson.md "Lataus ja purkautuminen": the film-capacitor photo comes right after the charging graph and does not explain it. Move it next to "Kapasitanssi" or "Suurin sallittu jännite", where its 275 V marking is used.
- inquiry.json ennuste-2: the prompt sentence "Kapasitanssi kertoo, kuinka paljon varausta kondensaattoriin tulee jännitettä kohti" hands the student the key to the reasoning. It is acceptable as scaffolding, but the justification then tests only the "irrotettu" step.
- tarkistus-3 model answer: a real TV supply capacitor often has a bleed resistor. Add "ellei laite purka sitä itse" so the model answer stays true. The safety conclusion is unchanged.

## Checked
- Path: hook, optional retrieval, two predictions, sim and experiments, conclusion, theory, example, Etsi virhe, transfer, exercises, checks, exit ticket. It follows the stage order and each prerequisite is listed in `prior`.
- The slot's goals are covered: plate-capacitor structure, dielectric through Q, U and W, qualitative charging and discharging, and E_max. There are no capacitor connections and no exponential function.
- Predictions can be refuted: koe-1 gives Q:U constant and a fourfold W; koe-3 gives U = 0,18 kV for glass at constant Q. I recomputed the values (88,5 pF, 44 nC, 11 and 44 µJ, 7,9 µJ) and they are consistent. Koe-1 and koe-3 lock the right parameters.
- The opening question is answered only in the example's check and the reflection, after the student has acted.
- The worked example has seven stages with one step each, solved symbolically first, and a reasonableness check that ties back to the Miksi question.
- Etsi virhe and the transfer task have misconception-based distractors and mistake feedback. The "half becomes internal energy" idea is repaired and the energy balance is checked.
- Tarkistus-2 uses figure options; the option figures are small at 390 px but legible. The explain criteria are observable and match the prompt.
- The sim at 390 px is understandable: circuit, graph with the W triangle, readout, and the text behind closed boxes.
- Finnish and terms match the glossary; the case after number+unit is correct.
- The exercise set is not judged here.
