VERDICT: PASS
CONTENT-HASH: ff7ad49ba795379d

## Blocking

## Polish
- lesson.md, Sarjaankytkentä, "Silloin ainoa reitti aukeaa" — for a student new to the term "aukeaa" reads as a route opening, the opposite of what happens — "Silloin ainoa reitti katkeaa, ja virta lakkaa kulkemasta koko piirissä."
- inquiry.json `siirto` — the transfer circuit has the same topology as the worked example (series resistor plus a parallel pair), so it tests the same recipe with new numbers — vary it (e.g. ask the branch current or the voltage across the parallel part, or put the parallel pair beside a second series resistor).
- inquiry.json `siirto` hint 3 — it computes R23, R and sets up I almost to the end; the student only types in a division — shorten it to R23 = 20 Ω and leave R and I to the student.
- inquiry.json `koe-2` intro — "Onko kokonaisresistanssi koskaan suurempi kuin pienempi vastuksista?" is awkward — "Onko kokonaisresistanssi koskaan yhtä suuri kuin pienempi vastus tai sitä suurempi?"
- inquiry.json `tarkistus-1` — the prompt asks two questions (the refrigerator current and the total current), so one right answer hides which half a student missed; acceptable, but the feedback could say which half is wrong for each distractor (it mostly does).

## Checked
- Learning path: Ohm's-law retrieval (optional) → two predictions → two experiments → theory → staged example; matches the slot goal (vastusten kytkennät) with no extra content; the hook is answered only in the reflection and theory.
- Predictions are arguable beforehand and refutable: koe-1 starts at the predicted R2 = 50 Ω and shows equal currents (refutes "first resistor takes more"); koe-2 starts at 100 Ω and shows 120 mA (refutes 30 mA and 60 mA). Variables locked, only R2 varied, min 2.
- Wrong options carry real misconceptions (current is used up, voltage splits equally, added resistor adds resistance); feedback names the evidence and repairs the idea.
- Sim at 390 and 1280 px: picture, controls and key values show; instructions, assumptions and calculation sit behind closed boxes; values are called model values; 1280 px puts the sim beside the experiments.
- Worked example has seven stages, one step per stage, symbolic before numeric, with a reasonableness check; figures sit after the paragraphs they explain; the transfer figure (fig 6) is legible at 390 px and its description gives the data but not the answer.
- Etsi virhe: each distractor has its own repairing feedback; the 1/R inversion mistake is the one students really make.
- Checks: a concept item with misconception distractors, a calculation, and an explain item with observable criteria and a model answer that matches the question; exit ticket tests the core idea (series sum, parallel inversion and why).
- Workload is about one hour; core path is short, with retrieval, reflection and the explain check optional.
- Finnish reads clearly at the S2 level; terms match the glossary (sarjaankytkentä, rinnankytkentä, kokonaisresistanssi).
