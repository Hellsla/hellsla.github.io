VERDICT: PASS
CONTENT-HASH: 7852e2c382acc868

## Blocking
(none)

## Polish
- inquiry.json ennuste-2 prompt and options — the prompt ("Kapasitanssi kertoo, kuinka paljon varausta jännitettä kohti") and three of four options already state that glass raises capacitance, so the student only has to decide Q = constant. Fix: drop the capacitance hint from the prompt and let the options argue about Q and field, so the prediction is not half-answered.
- inquiry.json koe-5 — läpilyönti is a slot goal, but the conclusion `johtopaatos` (after koe-1..3) and the predictions never touch it, and the experiment has no prediction to refute. Fix: add a one-line criterion/question on E_max (3 MV/m, U = E_max d) to a later check, or a short prediction "millä jännitteellä ilma lyö läpi 1 mm:n välillä?".
- lesson.md, "Kapasitanssi kertoo, kuinka paljon varausta jännite tuo" — paragraph is about 150 words with three ideas (verrannollisuus, määritelmä, rakenne). Fix: split into two paragraphs at "Kapasitanssi riippuu vain kondensaattorin rakenteesta".
- inquiry.json hook — "Paristot eivät pystyisi antamaan sellaista tehoa suoraan" gives away half of the opening answer before the student commits. Fix: leave the power remark to the Pohdi item and let the student propose why charging is slow.
- lesson.md, "Kaava" — fi-easy: "permittiivisyys" is used without a plain-language gloss beyond "kertoo, kuinka moninkertaiseksi"; add "eli aineen kyky heikentää kenttää" at first use.

## Checked
- Path: prerequisites (E = U/d, QU as energy, P = W : t) are retrieved before use; the opening question is answered by the example's 6,75 J / 6,8 kW and the 3,4 s charging time; no capacitor connections, charge curves qualitative only, as the slot says.
- Predictions: ennuste-1 is refutable by koe-1 (Q:U constant, W quadruples), ennuste-2 by koe-3 (Q fixed, U drops to 0,18 kV); each wrong option's feedback repairs its misconception and uses model values; reveal minimums fit the experiments. I recomputed the model values (88,5 pF, 44 µJ, 7,9 µJ): consistent.
- Variable control: each experiment varies one parameter and locks the rest; koe-4 and koe-5 are in the optional box, so the core workload is about one lesson.
- Simulation (capture koe-5 at 390, lab at 1280): picture, readout and slider labels legible, text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys; the (Q, U) graph with its orange triangle makes the energy rule visible.
- Example: seven stages, one step each, symbolic before numeric, unit conversion and reasonableness check tied back to the Miksi question.
- Etsi virhe: all three options are real mistakes (units, factor ½, squaring), with repairing feedback. The transfer task (½CU² lost as internal energy) has three progressive hints and mistake values.
- Checks: tarkistus-1 and -2 have misconception-based distractors; tarkistus-3 criteria are observable and match the prompt; the exit ticket tests Q = CU and the origin of ½.
- Finnish and fi-easy: terms match the glossary, difficult words (homogeeninen, verrannollinen, polarisoituu) are explained at first use; "sisäenergiaksi" wording follows the house rule.
- Misconceptions section and Tiivistelmä cover the three real errors (net charge, current through the dielectric, C depends on U).
- Exercises not judged (reviewed apart). Hash unchanged at the end.
