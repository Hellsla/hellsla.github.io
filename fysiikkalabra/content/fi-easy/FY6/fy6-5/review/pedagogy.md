VERDICT: PASS
CONTENT-HASH: 1486e60c2f055208

## Blocking

## Polish
- lesson.md "Esimerkki" — the example circuit has the same values as the investigated one (R2/R3 swapped, 12 V and R1 = 20 Ω, but the result is again 6,0 V, 0,30 A, 0,20 A and 0,10 A), so a student can copy numbers instead of the method — fix: change U or R1 so that V_B differs (e.g. U = 12 V, R1 = 10 Ω).
- lesson.md "Lintu johdolla" — "Ihmiselle tilanne ei ole vertailukelpoinen." is stiff — fix: "Ihmiseen tämä ei päde: ihminen ei saa koskea johtoon eikä lähestyä sitä."
- exit-ticket.json — both questions test the two laws, none the potential, the zero point or the graph, which are slot goals — fix: change the second question to "Nollakohta siirretään. Mikä muuttuu, mikä ei?"
- inquiry.json tarkistus-1 — a series-circuit ammeter question, so it tests the "current is used up" misconception but in a circuit without a junction; fine, though a check on the junction or the loop would better match this chapter.
- inquiry.json koe-1 — the intro asks "Kumpaan haaraan kulkee suurempi virta?" while R3 varies, so the answer changes between rows (R3 = 30 Ω gives equal currents) — fix: "Miten haarojen virtojen suhde muuttuu, kun R3 muuttuu?"

## Checked
- Learning path: bird hook, retrieval (Ohm), two predictions, three experiments (the third optional), theory, staged example, error-spotting, transfer, checks. The opening question is answered in "Lintu johdolla" and in the optional reflect. Goals covered: junction law, potential, zero point, potential graph, loop law. Nothing extra.
- Predictions are arguable and refutable: koe-1 (vary R3, min 2) and koe-2 (probe, min 3) give model values that can contradict each wrong option. Feedback names the misconception ("virta kuluu", "koko jännite joka kohdassa", "jännite vain lähteessä").
- Simulation (390 and 1280 px captures): circuit, potential colours, graph, readout and meter are readable. The text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys. The numbers are called model values. Nothing is clipped.
- The circuit figure with points A–F is legible at 360 px. The figure description carries the data. The prediction figure (circuit-q) shows only the question's data, not the potentials.
- Example: 7 stages, one step each, with a sanity check by both laws.
- Transfer task "siirto": three progressive hints, the mistakes (cm/m and km/m) are real, the solution is staged and the units are explained.
- Etsi virhe: the distractors are misconception-based (current equal, wrong I1). Finnish: simple sentences, glossary terms consistent, case forms after units correct.
- Explain criteria (johtopäätös, tarkistus-3) are observable and match the questions. Workload about one lesson, with the optional items clearly marked.
- Exercises are not reviewed here (separate packet).
