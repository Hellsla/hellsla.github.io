VERDICT: PASS
CONTENT-HASH: 8078a7a84b1e0a43

## Blocking
- None.

## Polish
- fy2-k4 e, solution: the first display equation ends in a comma and a new sentence ("Erotuksen epävarmuus ...") starts straight after it. The Finnish original reads smoothly. Rewrite so the sentence continues, or end the equation with a full stop.
- Some solution sentences are long: the Kaava and Sijoitus blocks (k3 a, k3 c, k7 c) have more than 30 tokens each. This is fine for equations. The prose sentences in k3 d and k7 d are 3 to 5 clauses long. Splitting them would help a Selkeä suomi reader.
- "säätövoima" and "perusvoima" (k1 h, k6 c, k4 d) get a gloss only once; add a short one at first use in the solutions.

## Checked
- Structure, points and selection rules are the same as the original: 10 items of 2 p, four tasks of 15 p (choose two), two tasks of 20 p (choose one), maximum 70 p, 120 min. `practice.py check` passes for fi-easy (7 tasks, 120 points).
- A script compared both `tasks.json` files: the same keys, list lengths, part ids, kinds, points, `correct` indexes, answer values and tolerances. All 261 LaTeX expressions in the solutions are identical to the original, and so are the formulas in the tasks. The physics, the data and the answers did not change.
- Every multiple-choice option keeps its original place and meaning. The distractors (kJ and Wh, hukan osuus, 487,5 MW, otsonikato) stay real errors. The glosses added (säteilyenergia, hukkalämpö, suuruusluokka, lämpöarvo, siirtohäviö) explain a term and do not point to the answer.
- Task statements add short term glosses (huipputeho, epävarmuus, kaukolämpöverkko, pelletti, voimansiirto, IPCC) in separate short sentences. They do not name the model or formula, and they do not give away what the student must work out. The rubrics, "Yleisiä virheitä" and "Hyväksytään myös" sections are complete and match the original.
- Every solution keeps the full form (Annettu, Kysytty, Periaate, Kaava, Muunnokset, Sijoitus, Vastaus, Järkevyys; word parts Kysytty, Periaate, Mallivastaus). The figure of k4 a is in place with its alt text.
- The figure and its alt text are the same as in the original. Phone use was not tested here.
- Hash is the same at the end (2f508c7710b8347d).
- Round 2: changes since 6563c217968f9baf checked. k1 e: "Hukkalämpö on lämpöä, jota laitteen ei ollut tarkoitus tuottaa." explains the term and does not hint at 120/400 or the answer. k1 j solution: the efektiivinen säteilylämpötila gloss is correct (temperature matching the radiation Earth emits) and keeps -18 and +15 degrees C. k5 d: "koko elinkaaren ajalta (rakentaminen, laitteiden valmistus, käyttö ja purkaminen)" in rubric and model answer is consistent, covers the original meaning and the rubric criterion still works. The rest re-verified briefly. Hash is 2f508c7710b8347d.
- Delta (task 88.4b, B 535): k6 d Vastaus now "vaihtelee voimakkaasti vuorokauden aikana, kuten taulukosta näkyy" and k5 b third criterion "Osa lämmöstä karkaa ...". Diff is only these two lines, no LaTeX or numbers touched, both match the approved wording. No other mention contradicts them (k6 d task text and rubric say only "vaihtelee"). `practice.py check FY2/koe` OK. Hash 8078a7a84b1e0a43.
