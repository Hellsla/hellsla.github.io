VERDICT: PASS
CONTENT-HASH: 86654cab0d0ebaf1

## Blocking

## Polish
- lesson.md (multimeter figure aria-label) — "osoitin on alueella 2 V" begins a sentence in lower case — "Osoitin on alueella 2 V."
- lesson.md "Valmistajan ilmoittama virheraja" — "Merkintä on sama kuin virhearviossa" refers to the earlier measurement lesson without naming it, and fy6-2's slot prerequisite lists only fy6-1 — add the link "(luku *Mittaaminen ja mittauksen luotettavuus*)" as inquiry.json `prior` already does.
- inquiry.json ennuste-2 prompt — the prompt already tells that the voltmeter's resistance is very large, which nearly gives the answer; the wrong options are still attractive, but consider moving the resistance values to the feedback or after the choice.
- lesson.md "Mittari vaikuttaa piiriin" — the paragraph on wrong connections is long (about ten sentences); split it into two paragraphs, one for the ammeter in parallel and one for the voltmeter in series, each next to its half of the "wrong" figure.
- inquiry.json siirto — the solution's closing paragraph (200 mA comparison with a nested aligned block) is long for a phone; shorten it or move it to a separate line.

## Checked
- Path: the opening question (how and why each meter is connected) is answered by koe-1, koe-2 and the conclusion. Goals met: connections, multimeter, range, meter effect on the circuit.
- Predictions: both can be refuted by the model. Series current 97,8 mA at both places, series voltmeter 4,50 V with the lamp off. Each option's feedback names the misconception.
- Variable control: only the connection varies and range and batteries are locked; koe-3 (range) is optional and fits the one-lesson workload.
- The simulation (390 px capture) is readable: the circuit diagram, the multimeter display and its connectors, text behind named boxes. The lamp and the purple arrows carry meaning together with the readout (not colour alone).
- Figures: connections, multimeter, wrong, error-bands are recognisable, uncluttered and match their descriptions without giving away the answers before the experiments.
- The example has seven stages, one step each, and the numbers are correct (0,0275 and 0,0095 V, 2 % and 0,67 %). It is not repeated by the exercises of the lesson page (siirto uses 10 A range and a small current).
- Etsi virhe: distractors come from real mistakes (2 V for two digits, percent as 0,5), and each feedback repairs the mistake. Siirto has three hints and mistake feedback; the arithmetic (152 %) is correct.
- Checks and exit ticket: tarkistus-1 has misconception-based distractors, tarkistus-3 has observable criteria; the exit ticket (OL, error limit) tests the core idea.
- Finnish: correct reading level for fi-easy, terms match the glossary; only the capital letter slip above.
- Exercises were not judged (reviewed apart).
