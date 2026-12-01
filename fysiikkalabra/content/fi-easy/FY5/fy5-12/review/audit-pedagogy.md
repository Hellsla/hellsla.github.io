VERDICT: PASS
CONTENT-HASH: 35eba6679b24fc5b

## Blocking

## Polish
1. lesson.md "Kuvion viivat" (about line 182) — dense paragraph for an S2 reader: n = 0 in two cases, the triangle inequality and line density in one block, near the 120-word limit — split into "Viivojen numerointi" and "Montako viivaa?"; the triangle argument can go or become a short note (Minor).
2. inquiry.json ennuste-1 — the prediction on pulses has no experiment: the sim models two point sources only, so its evidence is the static figure and the text — either add a pulse mode or word the feedback as "teoria ja kuva", not "evidence" (Minor).
3. lesson.md pysähdy "Onko energia hävinnyt?" (line 187) — the sentence right before the box already states the answer ("Solmuviivoille siirtyy vähemmän energiaa…") and the model answer repeats it word for word — move the energy sentence into the pysähdy answer only (Minor).
4. lesson.md line 113 — "Kaksi aaltoa voi kulkea samassa aineessa." — "Kaksi aaltoa voi" is a plural subject: "Kaksi aaltoa voivat kulkea samassa aineessa." (Minor).
5. inquiry.json ennuste-1 prompt — "Mitä tapahtuu, kun pulssit ovat kohdanneet?" is ambiguous between during and after the meeting — "Mitä narussa näkyy kohtaamishetkellä ja sen jälkeen?" (Minor).

## Checked
- Path: prerequisites (v = fλ, diffraction) → superposition with pulses → two-source pattern → Δs condition → example; the hook question is answered in koe-1, koe-2 and the explain item, and goals match the slot (Fourier optional).
- Predictions are committed before the evidence; ennuste-2 can be refuted by koe-1 (x = 1,4 cm gives Δs = 0,97 cm, A_P near 0). I checked the koe-1 and koe-2 values against s1, s2 from the sim geometry: correct.
- Variable control: koe-1 locks d and λ and varies x; koe-2 locks d and x and varies λ, so Δs stays at 2,0 cm. This separates "Δs alone" from Δs/λ well, and each wrong option's feedback cites the table.
- The sim emerges from summing waves; the capture at 390 px shows the pool, P, s1 and s2, the three traces, the readout and closed boxes, all legible and unclipped.
- Figures kuvio and ehdot (390 px captures) are uncluttered; solid vs dashed lines carry the meaning, not colour alone; alt texts do not reveal the answer.
- The example has seven stages, one step each, with a "voimakas vai heikko" question and a justified sanity check (2,5λ between 2λ and 3λ).
- The transfer task (first quiet point to f) is unfamiliar and has progressive hints and two real mistake values (2000, 32,9); the error-spotting item is a real misconception (Δs = λ treated as weakening).
- The exit ticket tests both conditions and the centre-line reasoning; the checks are concept, calculation and explain with observable criteria.
- Finnish is clear, the number + unit cases are right ("4,25 m:n päässä"), and the terms match the glossary.
- Workload is about one hour; Fourier and the reflect task are optional.
- Exercises were not judged (reviewed apart).

## Scores
- Dim 2 (activities fit topic): 4 — koe-2 is a strong control of variables; the pulse prediction has no experiment (Minor).
- Dim 3 (lesson form): 4 — staged example and good figures; one dense paragraph (Minor).
- Dim 4 (exercises/checks/exit ticket, lesson side): 4 — repairing feedback and observable criteria; nothing Major.
- Dim 5 (Finnish): 4 — one agreement slip (Minor).
- Dim 6 (phone usability): 5 — the sim and figures at 390 px are legible with closed boxes.
