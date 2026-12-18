VERDICT: PASS
CONTENT-HASH: 55b979e0492a8589

## Blocking
(none)

## Polish
- lesson.md "Esimerkki", stage "Kaava ratkaistuna" — opens with Q_v, Q_j and the combined T formula; CLAUDE.md "start from the basic principle" wants the balance $Q_\text{luovutettu}=Q_\text{vastaanotettu}$ written first (with the melted water's warming term) before T is solved. Add one aligned row with the balance, then the solved form.
- inquiry.json tarkistus-3 criterion 2 — "0-asteinen vesi viilentäisi vain sen verran kuin se itse lämpenee" is muddled. Replace with: "Vertaan: $334\,\text{kJ}$ riittäisi lämmittämään kilogramman vettä lähes $80\,\text{K}$, joten sulava jää sitoo paljon enemmän lämpöä kuin sama massa 0-asteista vettä."
- inquiry.json ennuste-2 — the correct option is the only one with numbers and the reason ("noin 13 g … vie noin 4 kJ"), so it can be picked by form and it states koe-2's answer. Give every option a comparable quantity, or shorten the correct one.
- lesson.md line ~194 "tason 3 tehtävässä" — the lesson text points the reader to a level-3 exercise for case 4; either solve case 4 in one sentence or drop the pointer (the student sees levels, not "taso 3" as a chapter reference).
- sim, koe-1 — the bars and "Lopputila" line already show the result at the initial state before *Sekoita*, so the student reads the answer instead of testing the prediction. The model computes the formula rather than letting the result emerge; consider showing the result only after mixing. Not a flaw of the physics.

## Checked
- Path: hook, optional retrieval, two predictions, sim, theory, example, exercises, checks, exit ticket; matches the slot's goals (melting heat and warming in one balance, whether all ice melts). Cases 3-4 (cold ice freezes water) are a mild extension but the sim, theory and check-c2 are consistent.
- Predictions have four misconception-based options; each wrong option's feedback names the energy comparison (25,1 kJ vs 33,4 kJ); koe-1 (min 3) and koe-2 (min 2) can refute them (15 °C, "sub-zero", "no extra ice"); variable control and locked parameters are right.
- Numbers verified: 24,7 g, 26,6 °C, 12,6 g, 6,05 °C, 39,9 g, 40 °C, 43,9 g and 438 g distractors, the Etsi virhe −26 °C, exit ticket 12,5 g.
- Worked example has seven stages, one step each, includes a reasonableness check and unit conversions; does not repeat the exercises' numbers.
- Etsi virhe and the numeric tasks have feedback that repairs the mistake, not just the answer; hints are progressive.
- Figures (3 captures opened): energy-balance bars legible at 390 px with labels and a dashed comparison line; sim at 390 and 1280 px is readable, text sits behind Käyttöohje, Mallin oletukset, Laskennan selitys.
- Finnish and glossary terms (ominaissulamislämpö, lämpötasapaino) correct; no wrong case after number+unit found.
- Workload about one lesson with the optional items skipped; exercises not judged (reviewed apart).
