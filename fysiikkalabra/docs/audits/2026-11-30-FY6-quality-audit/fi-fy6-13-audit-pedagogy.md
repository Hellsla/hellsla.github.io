VERDICT: PASS
CONTENT-HASH: 8cbd2cf885e59b88

Audit (full) of fy6-13 Kondensaattori ja sen energia. Counts: Critical 0, Major 2, Minor 6. Captures opened: lab at 1280 px, the charging figure at 390 px (legible, labelled).

## Blocking
(none)

## Polish
1. **Major** — inquiry.json `simulaatio` `model` ("Lataus ja purkautuminen tapahtuvat mallissa heti, joten kuva näyttää aina lopputilan"), `hook`, `pohdi`. The opening question is "miksi kerääminen kestää sekunteja mutta vapautuminen millisekunnin", and the slot asks for the charge and discharge curves; no prediction, experiment or data touches time. The answer is a theory paragraph ("Salamalaitteen paristot jaksavat antaa vain pientä tehoa") and one verbal check; the hook itself says "Paristot eivät pystyisi antamaan sellaista tehoa suoraan". Fix: a small task on the lataus figure (read the current at the start and the end, compare a large and a small resistor) or a prediction on charge time; drop the power remark from the hook.
2. **Major** — inquiry.json workload. Evidence: two predictions, five experiments (koe-1, 2, 3, 5 core; koe-4 optional), conclusion, nine theory sub-sections with four stops, then example, error item, transfer, three checks. The slot carries four goals (structure, dielectric, energy, breakdown/safety) plus qualitative charging. Fix: make koe-2 or koe-5 optional or move the breakdown to a short worked item; keep the experiments that carry the dielectric contrast (koe-3 and koe-4 as a pair).
3. **Minor** — inquiry.json `johtopaatos` `after` koe-1..3; `koe-5`. Evidence: koe-5 (läpilyönti) has no prediction and is outside the conclusion and the checks; koe-4, the connected case of the dielectric, is optional while the goal asks the effect "varauksen, jännitteen ja energian kautta". Fix: add koe-4 and koe-5 to the conclusion's criteria or fold them into one criterion each.
4. **Minor** — inquiry.json `ennuste-1`, `ennuste-2`. Evidence: the correct option of ennuste-1 states the mechanism "koska sekä varaus että jännite kaksinkertaistuvat" (the very thing koe-1 shows); ennuste-2's prompt gives the definition of capacitance and its correct option "kapasitanssi kasvaa" announces the dielectric effect; "Jännite häviää kokonaan" is a strawman. Fix: option wording as claims only; one plausible distractor instead of the strawman.
5. **Minor** — inquiry.json `tarkistus-2` title "Latauksen kuvaaja". Evidence: the options are verbal, no graph is shown, and the answer repeats the theory figure's description. Fix: show three current curves (figure id) and ask which is charging; no calculation check exists in the core checks (the optional one is tarkistus-3).
6. **Minor** — inquiry.json `kertaus` feedback "E = Pt". Evidence: the lesson says "E tarkoittaa tässä luvussa sähkökentän voimakkuutta" and uses W. Fix: "W = Pt".
7. **Minor** — lesson.md "Läpilyöntilujuus" and `tarkistus-3` model. Evidence: "avattua laitetta ei kosketa ennen kuin kondensaattorit on purettu" reads as if opening is acceptable. Fix: "laitetta ei avata eikä kosketa; kondensaattorin saa purkaa vain asiantunteva henkilö".
8. **Minor** — lesson.md dielectric split: "Eriste kasvattaa kapasitanssia" (Ydinajatus) and "Eriste, kun lähde on kytkettynä" (Kaava, after the example material) explain one idea twice. Fix: put the connected/disconnected table next to the polarisation figure.

## Checked
- Predictions are refutable; model values recomputed (8{,}5\,\text{pF}$, 1\to44\,\mu\text{J}$, /bin/bash{,}18\,\text{kV}$, {,}9\,\mu\text{J}$): consistent.
- Locked variables match each prediction.
- Example staged; "Järkevyys" ties back to the hook; half-energy loss correctly limited to the model.
- `siirto` and `virhe` feedback repair real errors (unit prefix, factor ½).
- Exit ticket q2 tests the core idea.
- Figures: polarisation and (Q, U) figures sit beside their paragraphs.

## Scores
- 2 Activities: 3: strong on energy and dielectric; time behaviour (the hook) is not investigated; five experiments.
- 3 Lesson form: 4: figures and staging good; dielectric split across two places.
- 4 Exercises and checks: 4: good feedback; the graph check has no graph.
- 5 Finnish: 4: correct; one notation slip in the retrieval feedback.
- 6 Phone: 4: layout checks pass; the sim shows five controls and a readout in one block.
