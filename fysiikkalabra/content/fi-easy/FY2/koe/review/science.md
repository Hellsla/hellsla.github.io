VERDICT: PASS
CONTENT-HASH: 8078a7a84b1e0a43

## Blocking
None.

## Polish
- fy2-k5 d (solution): the sentence after the new bracket ("Myös palvelinten ja muiden laitteiden valmistus sekä rakennuksen rakentaminen aiheuttavat päästöjä") now repeats the bracket. "Myös" could become a reason: "Esimerkiksi palvelinten valmistus aiheuttaa päästöjä."
- fy2-k4 d (solution), still open: "Talvella päivät ovat Suomessa lyhyitä, Aurinko on matalalla tai lumi peittää paneelit" reads as three alternatives.
- fy2-k1 g, still open: "kaksi kertaa niin paljon (massa) kuin aiemmin" is clumsy.

## Checked
- Delta (task 88.4b, B 535) from 2f508c7710b8347d: `git diff` shows only the two approved changes, word for word; no number or LaTeX touched.
- fy2-k6 d: "vaihtelee voimakkaasti vuorokauden aikana" fits the table (5600, 2100, 900 MW, i.e. 62 % to 10 % of 9000 MW). Rubric and k6 c agree. Annual energies recomputed: 23,7 and 34,7 TWh.
- fy2-k5 b: "Osa lämmöstä karkaa" fits 70 % recovered (122,6 of 175,2 GWh; 52,6 GWh is not) and matches the solution's wording. No other mention contradicts either change.

Earlier full check, still valid:
- Script comparison with content/fi/FY2/koe: same structure, points, kinds, answers, tolerances, correct indices, criteria keys and tags. The LaTeX spans are the same in every text field and solution section.
- Prose read again against the Finnish tasks and solutions: no other change of meaning.
- Recomputed with my own formulas: k1 54 kJ, 50/60 Wh, 70 %, 12,5 MW; k2 38,4 and 42,7 kWh, 3,88 h, 5,12 €; k3 4484 and 1686 kg, 8538 and 5328 kg CO₂; k4 5325 kWh, 35,5 %, 0,61 kW, 10,1 %; k5 175,2 GWh, 8176 (8400 from the rounded value); k6 40,9 % and 7,8 %, export 3500 MW, import 1900 MW, 69,6 GWh, 4640, 23,7 and 34,7 TWh; k7 2,16 MJ, 4,8, 2,67 h. All agree with the texts and answers.py.
- The bar heights in the k4 chart match the table.
- Each choice item has exactly one correct option. Scope stays in FY2.
- practice.py check FY2/koe: OK (this delta). Hash the same at the start and end.
